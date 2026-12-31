#!/bin/bash
# MODULE:    check_plate.sh
# AUTHOR(S): Yann Chemin
# PURPOSE:   Render test plates with plate.sh in throwaway projects and check
#            where the ink lands, on the cases that fail with the stock
#            modules: a sub-metre scale bar at a UTM northing of 4.8e6 m,
#            text in the margins, the double frame, the key panel with
#            evenly spaced rows, a render after plate_end, and a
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
echo "PLATE $GRASS_RENDER_WIDTH $GRASS_RENDER_HEIGHT $GRASS_RENDER_FRAME $PLATE_BAND $PLATE_SIDE" > "$W/geometry"
plate_end
# A wide plate: region and image differ in aspect, so text placed against the
# map rectangle instead of the page would move far from its anchor.
g.region n=4824860 s=4824852 e=722840 w=722800 res=0.1 --quiet
r.mapcalc "body = 1" --overwrite --quiet
plate_begin "$W/wide.png" 160
d.rast map=body
plate_frame "Test plate, synthetic grey" 10 5
echo "PLATE $GRASS_RENDER_WIDTH $GRASS_RENDER_HEIGHT $GRASS_RENDER_FRAME $PLATE_BAND $PLATE_SIDE" > "$W/geometry_wide"
plate_end
# A plate with a key panel: three rows, two dark swatches and a line.
plate_begin "$W/side.png" 160 50
d.rast map=body
plate_frame "Test plate, synthetic grey" 10 5
{ plate_legend_row "dark area" area 26:26:26 26:26:26
  plate_legend_row "blue area" area 26:26:26 63:134:190
  plate_legend_row "line" line 26:26:26 none "$(pt 2)"
  plate_legend_row "dark area again" area 26:26:26 26:26:26; } > "$W/key.txt"
plate_side_legend "Key" "$W/key.txt"
echo "PLATE $GRASS_RENDER_WIDTH $GRASS_RENDER_HEIGHT $GRASS_RENDER_FRAME $PLATE_BAND $PLATE_SIDE" > "$W/geometry_side"
plate_end
# A key below a portrait map: an image of its own, as wide as the plate.
plate_key "$W/key.png" "Key" "$W/key.txt" 1 160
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
PT = 300 / 72  # pixels per point at the default 300 dpi


def load(name):
    _, w, h, frame, band, side = (work / f"geometry{name}").read_text().split()
    t, b, l, r = (int(v) for v in frame.split(","))
    im = Image.open(work / f"{name.strip('_') or 'small'}.png").convert("RGB")
    dark = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 120 else 0)
    return dark, int(w), int(h), t, b, l, r, int(band), int(side)


def ink(dark, box):
    return dark.crop(box).getbbox() is not None


def longest_run(dark, box):
    """Longest horizontal run of dark pixels in a box."""
    crop = dark.crop(box)
    best = 0
    for y in range(crop.height):
        run = 0
        for x in range(crop.width):
            run = run + 1 if crop.getpixel((x, y)) else 0
            best = max(best, run)
    return best


checks = []
dark, w, h, t, b, l, r, band, _ = load("")
# The bar lies in the bottom margin, under the eastings: a solid dark run of
# 40 px or more, which no label makes. Above it the outer border is a long run
# too, so the box starts 13 pt below the band.
bar_box = (l - 2, b + band + int(13 * PT), r, b + band + int(19 * PT))
checks.append(("sub-metre scale bar drawn in the bottom margin", longest_run(dark, bar_box) >= 40))
checks.append(("eastings under the frame", ink(dark, (l, b + band + 2, r, b + band + int(11 * PT)))))
# The outer border is 1.2 pt (5 px) wide, centred on its line: crops of the
# left margin stop 4 px short of it.
checks.append(("northings left of the frame", ink(dark, (0, t, l - band - 4, b))))
checks.append(("credit lines at the foot", ink(dark, (0, b + band + int(28 * PT), w, h))))
checks.append(("no text cut at the right edge", not ink(dark, (w - 2, 0, w, h))))
# The double frame: the outer border runs the whole width of the frame above
# the band; the neatline at the body edge too (the body is light grey).
checks.append(("outer border drawn", longest_run(dark, (l - band, t - band - 3, r + band + 1, t - band + 4)) >= r - l))
checks.append(("neatline drawn", longest_run(dark, (l, t - 2, r, t + 3)) >= r - l - 4))
# Wide plate: positions, not just presence. The credit starts at the plate
# edge (3 pt), and the northings end before the outer border.
dark2, w2, h2, t2, b2, l2, r2, band2, _ = load("_wide")
credit_box = dark2.crop((0, b2 + band2 + int(28 * PT), w2, h2)).getbbox()
checks.append(("credit starts at the plate edge", credit_box is not None and credit_box[0] <= 25))
edge = l2 - band2 - 4
north_box = dark2.crop((0, t2, edge, b2)).getbbox()
checks.append(("northings end before the frame", north_box is not None and north_box[0] > 0 and north_box[2] < edge - 1))
# Key panel: ink right of the frame, and the rows evenly spaced. The swatch
# column (5 pt in from the box) is crossed by the four symbols; their centres
# must be the same distance apart (1 px of rounding allowed).
dark3, w3, h3, t3, b3, l3, r3, band3, side3 = load("_side")
x0 = r3 + band3 + int(10 * PT)
checks.append(("key drawn in the panel", side3 > 0 and ink(dark3, (x0, t3 - band3, w3, b3))))
col = x0 + int(10.5 * PT)
runs, start = [], None
for y in range(t3 - band3 + int(11 * PT), b3):
    on = dark3.getpixel((col, y)) > 0
    if on and start is None:
        start = y
    if not on and start is not None:
        runs.append((start + y) / 2)
        start = None
gaps = [b_ - a_ for a_, b_ in zip(runs, runs[1:])]
checks.append(("key rows evenly spaced", len(runs) == 4 and max(gaps) - min(gaps) <= 1))
# Key below a portrait map: an image 160 mm wide (1890 px at 300 dpi) with
# its four rows evenly spaced, read down the swatch column 2 + 4.5 pt in.
key = Image.open(work / "key.png").convert("RGB")
dk = ImageChops.difference(key, Image.new("RGB", key.size, "white")).convert("L").point(lambda v: 255 if v > 120 else 0)
col = int(6.5 * PT)
runs, start = [], None
for y in range(int(9.5 * PT), key.height):
    on = dk.getpixel((col, y)) > 0
    if on and start is None:
        start = y
    if not on and start is not None:
        runs.append((start + y) / 2)
        start = None
gaps = [b_ - a_ for a_, b_ in zip(runs, runs[1:])]
checks.append(("key image as wide as the map", key.width == 1890))
checks.append(("key image rows evenly spaced", len(runs) == 4 and max(gaps) - min(gaps) <= 1))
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
