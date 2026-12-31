# MODULE:    plate.sh
# AUTHOR(S): Yann Chemin
# PURPOSE:   A map frame for GRASS plates: the body drawn at its printed size,
#            coordinates outside the border, a segmented scale bar with its
#            label above it, a north arrow, a credit line and white-boxed
#            legends, identical on every plate of a document.
# SPDX-License-Identifier: Unlicense
#
# Source it inside a GRASS session (grass <project>/<mapset> --exec bash -c '...'),
# set the region, then:
#
#     . "$GRASSGIS/corpus/cartography/assets/frame/plate.sh"
#     plate_begin map.png 160                       # file, printed width in mm
#     d.rast map=ortho@PERMANENT                    # the map body
#     d.vect map=roads color=26:26:26 width="$(pt 0.8)"
#     plate_frame "Orthophoto, 13 October 2026, 0.2 m"   # furniture and credit
#     plate_legend_row "road" line 26:26:26 none "$(pt 0.8)" > key.txt
#     plate_legend "Key" key.txt 3,96               # after the frame
#
# Each rule below is measured and explained in the cartography pages of this
# corpus (output-composition, legends-layout, type-labels):
#
# - A plate is one PNG surface; layers stack only with
#   GRASS_RENDER_FILE_READ=TRUE, and a .pdf surface keeps only the last call.
# - The plate is drawn at its printed size (PLATE_DPI over the given width),
#   so a size in points, through pt(), prints at that size.
# - The body sits in an inner GRASS_RENDER_FRAME whose aspect is the
#   region's, so the map fills it with no letterbox; the margin round it holds
#   the coordinates and the credit, so no furniture text sits on the data.
# - Margin text goes through d.text under a page region (the body grown by
#   the margins) passed by WIND_OVERRIDE: d.text -p counts from, and clips
#   to, the map rectangle, not the frame.
# - The scale bar is drawn with d.graph in frame per cent: d.barscale cannot
#   draw a bar shorter than one unit (its length is an int), and d.graph -m
#   reads map coordinates as float, which at large northings leaves half a
#   metre.
# - Every coordinate computed in awk goes through printf "%.6f"; awk's own
#   print gives six significant digits.
# - The north arrow is anchored in points from the top-right corner, not in
#   per cent, so a short or wide plate does not cut it.
# - Legend rows are written here, nine pipe-separated fields, no comment or
#   blank line; GRASS_LEGEND_FILE is never exported.
# - Nothing hides its errors: a furniture call that fails stops the caller
#   under set -e.
#
# Side effects: plate_begin saves two regions, plate_body and plate_page, in
# the current mapset, and exports the GRASS_RENDER_* variables. Call
# plate_end (or unset GRASS_RENDER_FRAME) before any other rendering in the
# same shell, or the next image is drawn into the old body frame.

PLATE_DPI=${PLATE_DPI:-300}
PLATE_WIDTH_MM=${PLATE_WIDTH_MM:-160}
PLATE_INK=${PLATE_INK:-26:26:26}
PLATE_FONT=${PLATE_FONT:-DejaVuSans}

pt () {  # pt <points>: device pixels for a size in points at PLATE_DPI
    awk -v p="$1" -v d="$PLATE_DPI" 'BEGIN { v = int(p * d / 72 + 0.5); print (v < 1 ? 1 : v) }'
}

plate_begin () {  # plate_begin <file.png> [width_mm]: open a plate on the current region
    local file=$1 wmm=${2:-$PLATE_WIDTH_MM} wpx iw ih m units
    units=$(g.proj -g | sed -n 's/^units=//p')
    case $units in
    meters | metres | Meters | Metres) ;;
    *)
        echo "plate_begin: map units are '${units:-unknown}', not metres; the scale bar and grid need a projected CRS in metres" >&2
        return 1
        ;;
    esac
    : "${PLATE_CRS:=$(g.proj -g | awk -F= '$1 == "name" { n = $2 } $1 == "srid" { s = $2 } END { printf "%s%s", n, (s ? " (" s ")" : "") }'), metres; arrow to grid north}"
    eval "$(g.region -g | sed 's/^/PR_/')"
    wpx=$(awk -v m="$wmm" -v d="$PLATE_DPI" 'BEGIN { printf "%d", m * d / 25.4 + 0.5 }')
    PLATE_L=$(pt 46) PLATE_R=$(pt 6) PLATE_T=$(pt 6) PLATE_B=$(pt 30)
    iw=$((wpx - PLATE_L - PLATE_R))
    ih=$(awk -v w="$iw" -v n="$PR_n" -v s="$PR_s" -v e="$PR_e" -v x="$PR_w" \
        'BEGIN { printf "%d", w * (n - s) / (e - x) + 0.5 }')
    PLATE_IW=$iw PLATE_IH=$ih
    export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE="$file"
    export GRASS_RENDER_WIDTH=$wpx GRASS_RENDER_HEIGHT=$((ih + PLATE_T + PLATE_B))
    export GRASS_RENDER_FILE_READ=TRUE GRASS_RENDER_TRUECOLOR=TRUE
    export GRASS_FONT=$PLATE_FONT
    unset GRASS_LEGEND_FILE GRASS_RENDER_FRAME
    rm -f "$file"
    d.erase -f bgcolor=white
    export GRASS_RENDER_FRAME="$PLATE_T,$((PLATE_T + ih)),$PLATE_L,$((PLATE_L + iw))"
    PLATE_WIDTH_M=$(awk -v e="$PR_e" -v x="$PR_w" 'BEGIN { printf "%.6f", e - x }')
    # The page region: the body region grown by the margins (metres per
    # pixel times margin pixels), so that it covers the whole plate.
    m=$(awk -v W="$PLATE_WIDTH_M" -v w="$iw" 'BEGIN { printf "%.9f", W / w }')
    g.region save=plate_body --overwrite
    g.region n="$(awk -v v="$PR_n" -v p="$PLATE_T" -v m="$m" 'BEGIN { printf "%.6f", v + p * m }')" \
        s="$(awk -v v="$PR_s" -v p="$PLATE_B" -v m="$m" 'BEGIN { printf "%.6f", v - p * m }')" \
        e="$(awk -v v="$PR_e" -v p="$PLATE_R" -v m="$m" 'BEGIN { printf "%.6f", v + p * m }')" \
        w="$(awk -v v="$PR_w" -v p="$PLATE_L" -v m="$m" 'BEGIN { printf "%.6f", v - p * m }')" \
        save=plate_page --overwrite
    g.region region=plate_body
}

plate_end () {  # plate_end: stop drawing into the body frame of the last plate
    unset GRASS_RENDER_FRAME GRASS_RENDER_FILE
}

plate_text_px () {  # plate_text_px <x> <y> <align> <points> <text>: text at a pixel of the whole plate
    local size
    size=$(awk -v p="$(pt "$4")" -v H="$GRASS_RENDER_HEIGHT" 'BEGIN { printf "%.3f", 100 * p / H }')
    WIND_OVERRIDE=plate_page env -u GRASS_RENDER_FRAME d.text -p at="$1,$2" align="$3" \
        size="$size" color="$PLATE_INK" font="$PLATE_FONT" text="$5"
}

plate_bar_length () {  # plate_bar_length: 1, 2 or 5 x 10^n metres near a fifth of the body width
    awk -v W="$PLATE_WIDTH_M" 'BEGIN {
        t = W / 5; e = log(t) / log(10); p = 10 ^ (e < 0 ? int(e) - 1 : int(e))
        m = t / p; s = (m >= 5 ? 5 : (m >= 2 ? 2 : 1)); printf "%g", s * p }'
}

plate_legend_row () {  # plate_legend_row <label> <area|line|point|box> <line r:g:b> <fill r:g:b|none> [width]
    local sym type=$2
    case $2 in
    area) sym=legend/area ;;
    line) sym=legend/line ;;
    box) sym=basic/box type=point ;;
    point) sym=basic/circle ;;
    *)
        echo "plate_legend_row: unknown symbol kind '$2' (area, line, point or box)" >&2
        return 1
        ;;
    esac
    printf '%s|%s|%s|lf|%s|%s|%s|%s|0\n' "$1" "$sym" "$(pt 7)" "$3" "$4" "${5:-1}" "$type"
}

plate_legend () {  # plate_legend <title> <legend file> [at=x,y]: top-left anchor, per cent of the body
    d.legend.vect -b input="$2" at="${3:-3,96}" title="$1" \
        font="$PLATE_FONT" fontsize="$(pt 6.5)" title_fontsize="$(pt 7)" \
        symbol_size="$(pt 7)" fontcolor="$PLATE_INK" bgcolor=255:255:255 \
        border_color=120:120:120 border_width=1
}

plate_raster_legend () {  # plate_raster_legend <raster> <title> [at=b,t,l,r] [extra d.legend args]
    local map=$1 title=$2 at=${3:-40,80,3,7}
    shift 3 2>/dev/null || shift $#
    d.legend raster="$map" at="$at" title="$title" -b bgcolor=255:255:255 \
        border_color=120:120:120 font="$PLATE_FONT" fontsize="$(pt 6.5)" \
        title_fontsize="$(pt 7)" color="$PLATE_INK" "$@"
}

plate_fmt () {  # plate_fmt <tick>: printf format with the decimals a tick spacing needs
    awk -v t="$1" 'BEGIN { d = 0; while (t * 10 ^ d != int(t * 10 ^ d) && d < 3) d++; printf "%%.%df", d }'
}

plate_x () { awk -v x="$1" -v a="$PR_w" -v b="$PR_e" -v l="$PLATE_L" -v w="$PLATE_IW" \
    'BEGIN { printf "%d", l + (x - a) / (b - a) * w }'; }
plate_y () { awk -v y="$1" -v a="$PR_s" -v b="$PR_n" -v t0="$PLATE_T" -v h="$PLATE_IH" \
    'BEGIN { printf "%d", t0 + (b - y) / (b - a) * h }'; }

plate_scalebar () {  # plate_scalebar <length in m>: bottom-left bar, four segments, label above
    local len=$1 xs ys x0=4 y0 seg hgt padx pady lab ly
    xs=$(awk -v w="$PLATE_IW" 'BEGIN { printf "%.6f", 100 / w }')  # per cent per pixel
    ys=$(awk -v h="$PLATE_IH" 'BEGIN { printf "%.6f", 100 / h }')
    y0=$(awk -v y="$ys" -v p="$(pt 9)" 'BEGIN { printf "%.6f", p * y }')
    seg=$(awk -v l="$len" -v W="$PLATE_WIDTH_M" 'BEGIN { printf "%.6f", 25 * l / W }')
    hgt=$(awk -v y="$ys" -v p="$(pt 2.5)" 'BEGIN { printf "%.6f", p * y }')
    padx=$(awk -v x="$xs" -v p="$(pt 3)" 'BEGIN { printf "%.6f", p * x }')
    pady=$(awk -v y="$ys" -v p="$(pt 3)" 'BEGIN { printf "%.6f", p * y }')
    awk -v x="$x0" -v y="$y0" -v s="$seg" -v h="$hgt" -v px="$padx" -v py="$pady" -v ink="$PLATE_INK" '
        function box(a, b, c, d) { printf "polygon\n%.4f %.4f\n%.4f %.4f\n%.4f %.4f\n%.4f %.4f\n", a, b, c, b, c, d, a, d }
        BEGIN {
            print "color white"; box(x - px, y - py, x + 4 * s + 3.5 * px, y + h + 4.2 * py)
            for (i = 0; i < 4; i++) {
                print (i % 2 ? "color white" : "color " ink); box(x + i * s, y, x + (i + 1) * s, y + h)
            }
            print "color " ink
            printf "move %.4f %.4f\ndraw %.4f %.4f\ndraw %.4f %.4f\ndraw %.4f %.4f\ndraw %.4f %.4f\n",
                x, y, x + 4 * s, y, x + 4 * s, y + h, x, y + h, x, y
        }' | d.graph
    lab=$(awk -v l="$len" 'BEGIN { if (l < 1) printf "%g cm", l * 100; else if (l >= 1000) printf "%g km", l / 1000; else printf "%g m", l }')
    ly=$(awk -v t="$PLATE_T" -v h="$PLATE_IH" -v y="$y0" -v p="$(pt 4.5)" \
        'BEGIN { printf "%d", t + h * (1 - y / 100) - p }')  # baseline above the bar
    plate_text_px "$(awk -v l="$PLATE_L" -v w="$PLATE_IW" -v x="$x0" 'BEGIN { printf "%d", l + w * x / 100 }')" \
        "$ly" lc 6.5 0
    plate_text_px "$(awk -v l="$PLATE_L" -v w="$PLATE_IW" -v x="$x0" -v s="$seg" \
        'BEGIN { printf "%d", l + w * (x + 4 * s) / 100 }')" "$ly" lc 6.5 "$lab"
}

plate_frame () {  # plate_frame <credit text> [bar length in m] [tick spacing in m]
    local credit=$1 bar=${2:-} tick=${3:-} v f x
    bar=${bar:-$(plate_bar_length)}
    tick=${tick:-$bar}
    f=$(plate_fmt "$tick")
    # Inside the body: border, ticks and crosses at the grid nodes (no d.grid
    # labels: they print inside the frame, over the data), the scale bar
    # bottom left and the north arrow top right.
    d.grid size="$tick" -c -t color="$PLATE_INK" border_color="$PLATE_INK" width=1
    plate_scalebar "$bar"
    d.northarrow at="$(awk -v w="$PLATE_IW" -v p="$(pt 10)" 'BEGIN { printf "%.2f", 100 - 100 * p / w }'),$(awk -v h="$PLATE_IH" -v p="$(pt 16)" 'BEGIN { printf "%.2f", 100 - 100 * p / h }')" \
        style=1a color="$PLATE_INK" fill_color="$PLATE_INK" fontsize="$(pt 8)" width=1
    # In the margin: eastings under the body, northings to its left, at the
    # grid lines inside the region, a label too close to the edge skipped.
    for v in $(awk -v a="$PR_w" -v b="$PR_e" -v t="$tick" -v f="$f" \
        'BEGIN { for (k = int(a / t) + 1; k * t < b; k++) printf f "\n", k * t }'); do
        x=$(plate_x "$v")
        [ $((x + $(pt 16))) -lt "$GRASS_RENDER_WIDTH" ] || continue
        plate_text_px "$x" "$((PLATE_T + PLATE_IH + $(pt 2)))" uc 6 "$v"
    done
    for v in $(awk -v a="$PR_s" -v b="$PR_n" -v t="$tick" -v f="$f" \
        'BEGIN { for (k = int(a / t) + 1; k * t < b; k++) printf f "\n", k * t }'); do
        plate_text_px "$((PLATE_L - $(pt 2)))" "$(plate_y "$v")" cr 6 "$v"
    done
    # The credit starts at the plate edge, so a half-width plate holds it.
    plate_text_px "$(pt 3)" "$((PLATE_T + PLATE_IH + $(pt 11)))" ul 6 "$credit."
    plate_text_px "$(pt 3)" "$((PLATE_T + PLATE_IH + $(pt 19)))" ul 6 "$PLATE_CRS."
}
