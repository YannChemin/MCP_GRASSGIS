#!/usr/bin/env bash
# SPDX-License-Identifier: Unlicense
# Run every shipped render script and legend, and check what they draw.
#
# The corpus tests read the scripts; this one runs them. scripts/render_specimen.py makes one
# small vector map per layer, each in a cell of its own, and then compares the colour in every
# cell of every sheet with the call that should have drawn it. A class whose map, sign or font is
# missing leaves an empty cell and is named, where an exit code or a colour count would miss it.
# Not seen here: the shape of signs and dashes, and label halos, which have the colour of the paper.
#
#   bash scripts/check_render_runtime.sh
#   ONLY="render_ign_*" SECTIONS=sheets,legends JOBS=4 KEEP=/some/folder bash scripts/check_render_runtime.sh
#
# Sections: sheets, legends, stacking (what GRASS_RENDER_FILE_READ changes when a script draws
# straight into one file) and pdf (what a vector file keeps). KEEP names a folder for the images.
# RENDER names another folder of scripts.
# It starts its own GRASS sessions in a temporary project, so run it from a plain shell.
# Exit code: the number of scripts and legends that failed, at most 100.
# Progress goes to MetaMonitor (https://github.com/YannChemin/MetaMonitor), best effort.
set -uo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
RENDER=${RENDER:-$REPO/corpus/cartography/assets/render}
SECTIONS=${SECTIONS:-sheets,legends,stacking,pdf}
JOBS=${JOBS:-6}
DPI=${DPI:-150}
W=$(mktemp -d) || exit 1
trap 'rm -rf "$W"' EXIT
OUT=${KEEP:-$W/out}
mkdir -p "$OUT" "$W/spec"
want() { [[ ",$SECTIONS," == *",$1,"* ]]; }
tool() { python3 "$REPO/scripts/render_specimen.py" "$@"; }
# One thread each: the images are small, and the scripts run side by side.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MAGICK_THREAD_LIMIT=1
mm() { command -v mmctl >/dev/null && mmctl "$@" >/dev/null 2>&1 || true; }
# The messages of a session, without what grass itself says when it starts and stops.
session() { grass --tmp-mapset "$W/db/xy" --exec "$@"; }

tool make "$W/spec" || exit 1
read -r WIDTH HEIGHT <"$W/spec/size.txt"
ETCO=$(bash "$REPO/scripts/symbol_overlay.sh" "$W/etc") || exit 1
mkdir "$W/db" && grass -c XY "$W/db/xy" -e >/dev/null 2>&1 || { echo "cannot make a project" >&2; exit 1; }
export W WIDTH HEIGHT ETCO DPI RENDER OUT
grass "$W/db/xy/PERMANENT" --exec bash -c '
    g.region -s n=$HEIGHT s=0 e=$WIDTH w=0 res=1
    grep -v "^label_" "$W/spec/list.txt" | xargs -P '"$JOBS"' -I@ \
        v.in.ascii -n --quiet input="$W/spec/@.txt" output=spec_@ format=standard
    grep "^label_" "$W/spec/list.txt" | while read -r n; do
        v.in.ascii --quiet input="$W/spec/$n.txt" output="spec_$n" format=point \
            columns="x double precision, y double precision, name varchar(40), caps varchar(40)"
    done' >"$W/import.log" 2>&1
made=$(find "$W/db/xy/PERMANENT/vector" -maxdepth 1 -name 'spec_*' | wc -l)
asked=$(wc -l <"$W/spec/list.txt")
[ "$made" = "$asked" ] || { echo "only $made of $asked specimen maps" >&2; grep -m3 ERROR "$W/import.log" >&2; exit 1; }
echo "specimen: $made maps, one per layer the scripts name; sheet ${WIDTH}x${HEIGHT} px at $DPI dpi"

FAILS=0
mapfile -t STYLES < <(cd "$RENDER" && ls ${ONLY:-render_*}.sh | sed 's/\.sh$//')
[ ${#STYLES[@]} -gt 0 ] || { echo "no script matches ONLY=$ONLY" >&2; exit 1; }

one_sheet() {
    local n=$1 rc
    session bash -c 'export GRASS_ETCDIR="$ETCO" GRASS_ENCODING=UTF-8 SPEC=spec MS_DPI=$DPI
        export GRASS_RENDER_WIDTH=$WIDTH GRASS_RENDER_HEIGHT=$HEIGHT MS_OUT="$OUT/'"$n"'.png"
        g.region -d
        bash "$RENDER/'"$n"'.sh" 2>"$W/'"$n"'.err"; echo $? >"$W/'"$n"'.rc"' >/dev/null 2>&1
    rc=$(cat "$W/$n.rc" 2>/dev/null || echo none)
    {
        tool check "$RENDER/$n.sh" "$OUT/$n.png" "$W/spec" || echo "      FAULT"
        [ "$rc" = 0 ] || echo "      FAULT rc=$rc"
        if grep -qE 'ERROR|WARNING|rror:' "$W/$n.err"; then
            echo "      FAULT messages:"
            grep -E 'ERROR|WARNING|rror:' "$W/$n.err" | sort | uniq -c | sort -rn | head -3
        fi
    } >"$W/$n.result" 2>&1
}

if want sheets; then
    echo
    echo "=== sheets: the colour of every class, read back from its cell"
    k=0
    for n in "${STYLES[@]}"; do
        while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do sleep 0.1; done
        mm set grassgis-render-check $k --of ${#STYLES[@]} -n "Render scripts" -d "$n" --pid $$
        k=$((k + 1))
        one_sheet "$n" &
    done
    wait
    for n in "${STYLES[@]}"; do
        verdict=PASS
        grep -q FAULT "$W/$n.result" && { verdict=FAIL; FAILS=$((FAILS + 1)); }
        printf '  %-4s %-26s %s\n' "$verdict" "$n" "$(grep -v '^      FAULT$' "$W/$n.result")"
    done
fi

if want legends; then
    echo
    echo "=== legends: each .legend file through d.legend.vect"
    session bash -c 'export GRASS_ETCDIR="$ETCO" GRASS_ENCODING=UTF-8 GRASS_RENDER_IMMEDIATE=cairo
        export GRASS_RENDER_WIDTH=2600 GRASS_RENDER_HEIGHT=1000
        for n in "$@"; do
            GRASS_RENDER_FILE="$OUT/$n.legend.png" d.legend.vect input="$RENDER/$n.legend" at=1,99 \
                columns=5 fontsize=14 sub_fontsize=17 symbol_size=20 font=DejaVuSans \
                sub_font=DejaVuSans 2>"$W/$n.legend.err"
            echo $? >"$W/$n.legend.rc"
        done' _ "${STYLES[@]}" >/dev/null 2>&1
    bad=0
    for n in "${STYLES[@]}"; do
        if [ "$(cat "$W/$n.legend.rc" 2>/dev/null)" != 0 ] || [ -s "$W/$n.legend.err" ] || [ ! -s "$OUT/$n.legend.png" ]; then
            bad=$((bad + 1))
            echo "  FAIL $n $(head -1 "$W/$n.legend.err" 2>/dev/null)"
        fi
    done
    FAILS=$((FAILS + bad))
    echo "  $((${#STYLES[@]} - bad)) of ${#STYLES[@]} drawn without a message"
fi

# Without MS_OUT a script draws straight into GRASS_RENDER_FILE, and each call then starts from
# a blank page unless GRASS_RENDER_FILE_READ is exactly TRUE. A vector file never stacks.
direct() { # output file, value of GRASS_RENDER_FILE_READ
    FILE=$1 READ=$2 session bash -c 'export GRASS_ETCDIR="$ETCO" GRASS_ENCODING=UTF-8 SPEC=spec MS_DPI=$DPI
        export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE="$FILE"
        export GRASS_RENDER_WIDTH=$WIDTH GRASS_RENDER_HEIGHT=$HEIGHT GRASS_RENDER_FILE_READ=$READ
        g.region -d
        bash "$RENDER/render_ign_classique.sh"' >/dev/null 2>"$W/direct.err"
    echo "rc=$? errors=$(grep -c ERROR "$W/direct.err")"
}
if want stacking; then
    echo
    echo "=== stacking: render_ign_classique.sh straight into one PNG, MS_OUT unset"
    for read in FALSE TRUE; do
        said=$(direct "$OUT/direct_$read.png" $read)
        echo "  GRASS_RENDER_FILE_READ=$read: $said $(tool measure "$OUT/direct_$read.png")"
    done
fi
if want pdf; then
    echo
    echo "=== pdf: the same script straight into a PDF"
    said=$(direct "$OUT/direct.pdf" TRUE)
    pdftoppm -png -r 72 -singlefile "$OUT/direct.pdf" "$OUT/direct_pdf" 2>/dev/null
    echo "  $said bytes=$(stat -c %s "$OUT/direct.pdf" 2>/dev/null) page=$(pdfinfo "$OUT/direct.pdf" 2>/dev/null |
        awk '/Page size/ { print $3 "x" $5 }') images=$(pdfimages -list "$OUT/direct.pdf" 2>/dev/null | awk 'NR > 2' | wc -l)"
    echo "  the page at 72 dpi: $(tool measure "$OUT/direct_pdf.png")"
fi
echo
echo "failed: $FAILS"
if [ "$FAILS" = 0 ]; then mm done grassgis-render-check; else mm fail grassgis-render-check -d "$FAILS failed"; fi
exit $((FAILS > 100 ? 100 : FAILS))
