#!/usr/bin/env bash
# SPDX-License-Identifier: Unlicense
# Runtime check for the shipped style sheets in corpus/cartography/assets/render/.
#
# The corpus test (tests/grassgis_test.py) only validates the scripts against this build's
# module interfaces, statically. This script actually runs every style sheet twice - once on a
# specimen of areas (the fill/line paths) and once on a specimen of points (the icon/glyph
# paths) - with the environment each script's own header prescribes, and measures the plate.
# The measurement is what catches the expensive silent failure: a run without
# GRASS_RENDER_FILE_READ=TRUE exits 0 with every message clean and produces a plate holding
# only its last layer (measured: 32 295 B / 18 810 ink px / 259 colours instead of
# 46 426 B / 624 427 ink px / 556 colours for render_ign_classique.sh).
#
# Needs a GRASS session. From the repository root:
#
#   grass --tmp-project XY --exec bash scripts/check_render_runtime.sh
#
# Exit code is the number of style sheets that failed (0 = all good).

set -uo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
S=$REPO/corpus/cartography/assets/render
W=${TMPDIR:-/tmp}/grassgis-render-check.$$
mkdir -p "$W" || exit 1
trap 'rm -rf "$W"' EXIT

SIZE=${SIZE:-900}    # device edge in px; 900 keeps a plate readable and the run near 1 min/style
DPI=${DPI:-150}
# Which blocks to run, and which sheets in the big one. Each block is 1-4 min, so they can be
# run apart: SECTIONS=points bash scripts/check_render_runtime.sh
SECTIONS=${SECTIONS:-contrast,areas,points,pdf}
ONLY=${ONLY:-render_*}
want() { [[ ",$SECTIONS," == *",$1,"* ]]; }

# --- specimens ------------------------------------------------------------------------------
# Every class code any script filters on, distributed over the features by cat.
grep -ho "where=\"cls = '[^']*'\"" $S/render_*.sh | sed "s/where=\"cls = '//;s/'\"//" | sort -u >$W/cls.txt
NCODES=$(wc -l <$W/cls.txt)
assign() { # $1 = map
    local sql
    sql=$(python3 -c "
cls=[l.strip() for l in open('$W/cls.txt') if l.strip()]
cases=' '.join(\"WHEN %d THEN '%s'\" % (i, c) for i, c in enumerate(cls))
print('UPDATE $1 SET cls = CASE cat %% %d %s END' % (len(cls), cases))")
    db.execute sql="$sql" 2>&1 | grep -i '^ERROR' || true
}

g.region n=10000 s=0 e=10000 w=0 res=100 -m >/dev/null
v.mkgrid --overwrite map=spec_area grid=25,25 type=area >/dev/null 2>&1
v.db.addcolumn map=spec_area columns="cls varchar(60), name varchar(60)" >/dev/null 2>&1
assign spec_area
# v.db.update has map/layer/column/value/query_column/where/sqliteextra and nothing else:
# query= and values= are not options ("Sorry, <values> is not a valid parameter") and value=
# takes the literal as-is, so quoting it here would store the quote characters.
v.db.update map=spec_area column=name value="feature" >/dev/null 2>&1

# v.random writes no attribute table, so addtable must come before addcolumn (verified here:
# without it the cls update lands nowhere and every icon= call filters to nothing).
v.random --overwrite n=500 out=spec_point >/dev/null 2>&1
v.db.addtable map=spec_point >/dev/null 2>&1
v.db.addcolumn map=spec_point columns="cls varchar(60), name varchar(60)" >/dev/null 2>&1
assign spec_point
v.db.update map=spec_point column=name value="place" >/dev/null 2>&1

filled() { v.db.select map=$1 column=$2 separator=newline 2>/dev/null | grep -c .; }
echo "specimens: spec_area ($(v.info -t map=spec_area | grep -o 'areas=[0-9]*')), spec_point ($(v.info -t map=spec_point | grep -o 'points=[0-9]*')), $NCODES class codes"
echo "           cls filled: areas=$(filled spec_area cls) points=$(filled spec_point cls); name: areas=$(filled spec_area name) points=$(filled spec_point name)"
echo "device: ${SIZE}x${SIZE} px at DPI=$DPI"
echo

# --- measuring ------------------------------------------------------------------------------
plate() { # bytes / non-white pixels / distinct colours, the three numbers that separate a
    python3 -c "  # real plate from a truncated one
import os, sys
from PIL import Image
f = '$1'
if not os.path.exists(f):
    print('MISSING  ink=-1  colours=-1'); sys.exit()
im = Image.open(f).convert('RGB')
px = list(im.getdata())
print('bytes=%-8d ink=%-8d colours=%d' % (
    os.path.getsize(f), sum(1 for c in px if c != (255, 255, 255)), len(set(px) - {(255, 255, 255)})))"
}

FAILS=0
run_style() { # $1 script  $2 specimen tag  $3 SPEC
    local name out rc errs m ink cols verdict
    name=$(basename "$1" .sh)
    out=$W/${name}_$2.png
    rm -f "$out"
    export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE="$out" GRASS_RENDER_FILE_READ=TRUE
    export GRASS_RENDER_WIDTH=$SIZE GRASS_RENDER_HEIGHT=$SIZE SPEC=$3
    DPI=$DPI bash "$1" >$W/${name}_$2.out 2>$W/${name}_$2.err
    rc=$?
    errs=$(grep -ciE '^ERROR|Traceback' $W/${name}_$2.err)
    m=$(plate "$out")
    ink=$(sed 's/.*ink=\([-0-9]*\).*/\1/' <<<"$m")
    cols=$(sed 's/.*colours=\([0-9]*\).*/\1/' <<<"$m")
    # a stacked plate keeps dozens of colours and paints; a truncated one sits near 1-2 colours
    if [ $rc -eq 0 ] && [ "$errs" -eq 0 ] && [ "$ink" -gt 5000 ] && [ "$cols" -gt 20 ]; then
        verdict=PASS
    else
        verdict=FAIL
        FAILS=$((FAILS + 1))
        grep -iE '^ERROR|Traceback' $W/${name}_$2.err | sort | uniq -c | sort -rn | head -2
    fi
    printf "  %-24s %-6s %s  %s\n" "$name" "$2" "$m" "$verdict"
}

# --- the trap itself, first and on a clean session -------------------------------------------
# This is the number the corpus quotes, so it is measured before anything else has run: the
# same sheet, the same specimen, once without GRASS_RENDER_FILE_READ and once with it. The
# "with" row must equal that sheet's row in the area table below. If it does not, something
# outside the script changed between the two runs: the sheets link glyph directories into
# $GISBASE/etc/symbol at start, and deleting those links while a run is in flight made the
# last sheet of one run drop from 556 colours to 64 (icon= calls stop resolving their symbols).
# Rebuilding the corpus during a run is the other thing not to do, for the same reason.
if want contrast; then
    echo "=== GRASS_RENDER_FILE_READ is load-bearing (same sheet, same specimen, twice)"
    SCRIPT=$S/render_ign_classique.sh
    export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_WIDTH=$SIZE GRASS_RENDER_HEIGHT=$SIZE SPEC=spec_area
    unset GRASS_RENDER_FILE_READ
    export GRASS_RENDER_FILE=$W/noread.png
    DPI=$DPI bash $SCRIPT >/dev/null 2>$W/noread.err
    printf "  without GRASS_RENDER_FILE_READ  : %s\n" "$(plate $W/noread.png)"
    export GRASS_RENDER_FILE_READ=TRUE
    export GRASS_RENDER_FILE=$W/yesread.png
    DPI=$DPI bash $SCRIPT >/dev/null 2>$W/yesread.err
    printf "  with GRASS_RENDER_FILE_READ=TRUE: %s\n" "$(plate $W/yesread.png)"
    echo
fi

if want areas; then
    echo "=== every style sheet, area specimen (fills, rules, casings, legend)"
    for f in $S/${ONLY:-render_*}.sh; do run_style "$f" areas spec_area; done
    echo
fi
if want points; then
    echo "=== the icon/glyph paths, point specimen (glyph anti-aliasing is what makes the colour count jump)"
    for f in $S/render_ign_classique.sh $S/render_fr_ign25.sh $S/render_us_usgs_tm.sh; do
        run_style "$f" points spec_point
    done
    echo
fi

# --- the vector surface, where the same script cannot stack at all ----------------------------
# .pdf/.ps/.svg force do_read = 0 in cairodriver/graph.c, so a sheet run straight to .pdf ends up
# holding only its LAST call. The file is measured twice: as a file (bytes, embedded images) and
# as paper (the page rasterised at 72 ppi, ink and colour counts).
if want pdf; then
    echo "=== the same sheet straight to .pdf (a vector surface cannot stack)"
    SCRIPT=$S/render_ign_classique.sh
    export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_WIDTH=$SIZE GRASS_RENDER_HEIGHT=$SIZE SPEC=spec_area
    export GRASS_RENDER_FILE_READ=TRUE          # set, and still ignored on this surface
    export GRASS_RENDER_FILE=$W/plate.pdf
    rm -f $W/plate.pdf
    DPI=$DPI bash $SCRIPT >/dev/null 2>$W/pdf.err
    echo "  rc=$? errors=$(grep -ciE '^ERROR|Traceback' $W/pdf.err)  file=$W/plate.pdf bytes=$(stat -c%s $W/plate.pdf 2>/dev/null) page=$(pdfinfo $W/plate.pdf 2>/dev/null | awk '/Page size/{print $3,$4,$5,$6}') images=$(pdfimages -list $W/plate.pdf 2>/dev/null | awk 'NR>2&&NF>3{n++}END{print n+0}')"
    pdftoppm -png -r 72 -singlefile $W/plate.pdf $W/pdf_page >/dev/null 2>&1
    echo "  rendered page (72 ppi): $(plate $W/pdf_page.png)   <- only d.legend.vect, the last call"
    if [ ! -f $W/yesread.png ]; then    # the contrast section makes this; make it if it did not run
        export GRASS_RENDER_FILE=$W/yesread.png
        rm -f $W/yesread.png
        DPI=$DPI bash $SCRIPT >/dev/null 2>$W/yesread.err
    fi
    echo "  for comparison, the raster plate of the same sheet: $(plate $W/yesread.png)"
    echo
fi

echo
echo "failing style sheets: $FAILS"
exit "$FAILS"
