#!/bin/bash
# MODULE:    check_plate.sh
# AUTHOR(S): Yann Chemin
# PURPOSE:   Render test plates with plate.sh in throwaway projects and check
#            where the ink lands, on the cases that fail with the stock
#            modules: a sub-metre scale bar at a UTM northing of 4.8e6 m,
#            text in the margins, a render after plate_end, and a
#            latitude-longitude project.
# SPDX-License-Identifier: Unlicense
#
# Needs GRASS (grass on PATH) and python3 with Pillow. Prints one line per
# check and exits non-zero if any fails:
#
#     bash corpus/cartography/assets/frame/check_plate.sh
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

grass --tmp-project EPSG:32631 --exec bash -c '
set -eu
. "'"$HERE"'/plate.sh"
W="'"$WORK"'"
g.region n=4824852.70 s=4824851.10 e=722823.60 w=722822.10 res=0.03 --quiet
r.mapcalc "body = 1" --quiet
r.colors map=body rules=- --quiet <<EOF
1 200:200:200
EOF
plate_begin "$W/small.png" 120
d.rast map=body
plate_frame "Test plate, synthetic grey" 0.5 0.5
echo "PLATE $GRASS_RENDER_WIDTH $GRASS_RENDER_HEIGHT $GRASS_RENDER_FRAME" > "$W/geometry"
plate_end
# A wide plate: region and image differ in aspect, so text placed against the
# map rectangle instead of the page would move far from its anchor.
g.region n=4824860 s=4824852 e=722840 w=722800 res=0.1 --quiet
r.mapcalc "body = 1" --overwrite --quiet
plate_begin "$W/wide.png" 160
d.rast map=body
plate_frame "Test plate, synthetic grey" 10 5
echo "PLATE $GRASS_RENDER_WIDTH $GRASS_RENDER_HEIGHT $GRASS_RENDER_FRAME" > "$W/geometry_wide"
plate_end
env GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE="$W/after.png" \
    GRASS_RENDER_WIDTH=200 GRASS_RENDER_HEIGHT=200 GRASS_RENDER_TRUECOLOR=TRUE d.rast map=body
' >"$WORK/run.log" 2>&1 || { echo "FAIL rendering (see below)"; cat "$WORK/run.log"; exit 1; }

grass --tmp-project EPSG:4326 --exec bash -c '
. "'"$HERE"'/plate.sh"
g.region n=1 s=0 e=1 w=0 res=0.1 --quiet
plate_begin "'"$WORK"'/ll.png" 100 && echo ACCEPTED || echo REFUSED
' >"$WORK/ll.log" 2>&1

python3 - "$WORK" <<'PY'
import sys
from pathlib import Path

from PIL import Image, ImageChops

work = Path(sys.argv[1])
_, w, h, frame = (work / "geometry").read_text().split()
w, h = int(w), int(h)
t, b, l, r = (int(v) for v in frame.split(","))
im = Image.open(work / "small.png").convert("RGB")
dark = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 120 else 0)


def ink(box):
    return dark.crop(box).getbbox() is not None


checks = []
# The bar: a solid dark run of 40 px or more in the lower-left of the body.
# Its labels, the ticks and the grid crosses are shorter strokes, and the box
# stops short of the frame line itself.
def longest_run(box):
    crop = dark.crop(box)
    best = 0
    for y in range(crop.height):
        run = 0
        for x in range(crop.width):
            run = run + 1 if crop.getpixel((x, y)) else 0
            best = max(best, run)
    return best


bar_box = (l + 6, b - (b - t) // 6, l + (r - l) // 2, b - 6)
checks.append(("sub-metre scale bar drawn in the body", longest_run(bar_box) >= 40))
# Eastings under the body, northings left of it, credit lines under the eastings.
checks.append(("eastings in the bottom margin", ink((l, b + 2, r, b + (h - b) // 3))))
checks.append(("northings in the left margin", ink((0, t, l - 2, b))))
checks.append(("credit lines below the eastings", ink((0, b + (h - b) // 3, w, h))))
# Nothing cut by the right edge: the last column of the margin stays white.
checks.append(("no text cut at the right edge", not ink((w - 2, b, w, h))))
# Wide plate: positions, not just presence. The credit starts at the plate
# edge (pt 3 = 12 px at 300 dpi), and the northings end before the frame line.
_, w2, h2, frame2 = (work / "geometry_wide").read_text().split()
w2, h2 = int(w2), int(h2)
t2, b2, l2, r2 = (int(v) for v in frame2.split(","))
im2 = Image.open(work / "wide.png").convert("RGB")
dark2 = ImageChops.difference(im2, Image.new("RGB", im2.size, "white")).convert("L").point(lambda v: 255 if v > 120 else 0)
credit_box = dark2.crop((0, b2 + (h2 - b2) // 3, w2, h2)).getbbox()
checks.append(("credit starts at the plate edge", credit_box is not None and credit_box[0] <= 25))
north_box = dark2.crop((0, t2, l2 - 2, b2)).getbbox()
checks.append(("northings end before the frame line", north_box is not None and north_box[2] <= l2 - 2 and north_box[0] > 0))
after = Image.open(work / "after.png").convert("RGB")
grey = ImageChops.difference(after, Image.new("RGB", after.size, "white")).convert("L").point(lambda v: 255 if v > 10 else 0)
# The region is not square, so the map is letterboxed on one axis; it must
# still span the whole image on the other. A leaked frame would confine it to
# the old body rectangle, which lies largely outside a 200 x 200 image.
x0, y0, x1, y1 = grey.getbbox() or (0, 0, 0, 0)
checks.append(("render after plate_end fills its image", (x0, x1) == (0, 200) or (y0, y1) == (0, 200)))
checks.append(("latitude-longitude project refused", "REFUSED" in (work / "ll.log").read_text()))

failed = 0
for name, ok in checks:
    print(("ok   " if ok else "FAIL ") + name)
    failed += not ok
sys.exit(1 if failed else 0)
PY
