# MODULE:    plate.sh
# AUTHOR(S): Yann Chemin
# PURPOSE:   A map frame for GRASS plates after the conventions of IGN paper
#            maps: the body at its printed size inside a double frame (thin
#            neatline, heavier outer border, a band between them carrying the
#            grid ticks), coordinates outside the frame with their leading
#            digits set small, the scale (graphic and numeric), the north
#            arrow, the grid convergence and the credit in the bottom margin,
#            and the key in a panel of its own to the right of the map.
# SPDX-License-Identifier: Unlicense
#
# Source it inside a GRASS session (grass <project>/<mapset> --exec bash -c '...'),
# set the region, then:
#
#     . "$GRASSGIS/corpus/cartography/assets/frame/plate.sh"
#     plate_begin map.png 249 70                    # file, width mm, key panel mm
#     d.rast map=ortho@PERMANENT                    # the map body
#     d.vect map=roads color=26:26:26 width="$(pt 0.8)"
#     plate_frame "Orthophoto, 13 October 2026, 0.2 m"   # frame and marginalia
#     plate_legend_row "road" line 26:26:26 none "$(pt 0.8)" > key.txt
#     plate_side_legend "Key" key.txt               # in the panel, top aligned
#     plate_end
#
# Where the key goes, by layout:
#
# - a single map on a landscape page: in the key panel right of the map
#   (plate_begin <png> 249 <panel mm>, then plate_side_legend);
# - a single map on a portrait page: the plate takes the full text width and
#   the key goes below it, as an image of its own (plate_key or
#   plate_raster_key), set in a box under the map by the document. A key on
#   the body would cost map area, and a key panel would cost map width;
# - a pair of maps side by side: each key as an image of its own, the two set
#   in one box under the pair;
# - plate_legend (a key on the body) only where none of these is possible.
#
# What follows IGN practice, and what does not. IGN sheets set every piece of
# furniture in the margin and keep the map face for the map; they frame it
# with a neatline and a heavier outer line, tick the grid in the band between
# the two, write grid values with the significant digits large and the
# leading ones small, give the scale both as a bar and as a ratio, state the
# angle between grid and geographic north, and set the key apart from the
# map. The sizes here (0.5 pt neatline, 1.2 pt border, 4 pt band, 6.5 and
# 4.5 pt figures) are chosen for a report page, not taken from an IGN
# specification (TODO verify against the Type 2010 sheet layout); IGN also
# shows the magnetic declination, which needs a field model and is left out.
#
# Each GRASS rule below is measured and explained in the cartography pages of
# this corpus (output-composition, legends-layout, type-labels):
#
# - A plate is one PNG surface; layers stack only with
#   GRASS_RENDER_FILE_READ=TRUE, and a .pdf surface keeps only the last call.
# - The plate is drawn at its printed size (PLATE_DPI over the given width),
#   so a size in points, through pt(), prints at that size, and the ratio
#   scale holds when the image is printed at that width.
# - The body sits in an inner GRASS_RENDER_FRAME whose aspect is the
#   region's, so the map fills it with no letterbox.
# - Everything outside the body (frame lines, ticks, scale, text, arrow, key)
#   is drawn with no frame under a page region (the body grown by the
#   margins) passed by WIND_OVERRIDE: d.text, d.graph and d.northarrow count
#   from, and clip to, the map rectangle, which is then the whole image.
# - The scale bar is d.graph in per cent: d.barscale cannot draw a bar
#   shorter than one unit (its length is an int), and d.graph -m reads map
#   coordinates as float, which at large northings leaves half a metre.
# - Every coordinate computed in awk goes through printf; awk's own print
#   gives six significant digits.
# - Legend rows are written here, nine pipe-separated fields, no comment or
#   blank line; GRASS_LEGEND_FILE is never exported.
# - Figure widths are computed, not measured per label: DejaVu Sans digits
#   are all one width (tabular figures), and d.text sets them 0.69 of the
#   point size apart (measured on ten-digit strings at 4.5 and 6.5 pt; the
#   font file says 0.636 em, so d.text's size is not quite the em), a
#   decimal point 0.37. Another PLATE_FONT needs PLATE_DIGIT_EM to match.
# - Nothing hides its errors: a furniture call that fails stops the caller
#   under set -e.
#
# Side effects: plate_begin saves two regions, plate_body and plate_page, in
# the current mapset, and exports the GRASS_RENDER_* variables. Call
# plate_end before any other rendering in the same shell, or the next image
# is drawn into the old body frame.

PLATE_DPI=${PLATE_DPI:-300}
PLATE_WIDTH_MM=${PLATE_WIDTH_MM:-160}
PLATE_INK=${PLATE_INK:-26:26:26}
PLATE_FONT=${PLATE_FONT:-DejaVuSans}
PLATE_DIGIT_EM=${PLATE_DIGIT_EM:-0.69}

pt () {  # pt <points>: device pixels for a size in points at PLATE_DPI
    awk -v p="$1" -v d="$PLATE_DPI" 'BEGIN { v = int(p * d / 72 + 0.5); print (v < 1 ? 1 : v) }'
}

plate_convergence () {  # plate_convergence: grid convergence in degrees at the region centre (UTM only)
    # gamma = atan(tan(lon - lon0) sin(lat)); positive east of the central
    # meridian, where true north lies west of grid north (northern hemisphere).
    local zone ll
    zone=$(g.proj -g | sed -n 's/^zone=//p')
    [ -n "$zone" ] || return 0
    ll=$(m.proj -od coordinates="$(awk -v a="$PR_w" -v b="$PR_e" 'BEGIN { printf "%.3f", (a + b) / 2 }'),$(awk -v a="$PR_s" -v b="$PR_n" 'BEGIN { printf "%.3f", (a + b) / 2 }')" separator=space)
    echo "$ll" | awk -v z="$zone" '{
        pi = atan2(0, -1); l0 = 6 * z - 183
        g = atan2(sin(($1 - l0) * pi / 180) / cos(($1 - l0) * pi / 180) * sin($2 * pi / 180), 1) * 180 / pi
        printf "%.1f", g }'
}

plate_begin () {  # plate_begin <file.png> [width_mm] [key panel mm]: open a plate on the current region
    local file=$1 wmm=${2:-$PLATE_WIDTH_MM} side=${3:-0} wpx iw ih m units conv
    units=$(g.proj -g | sed -n 's/^units=//p')
    case $units in
    meters | metres | Meters | Metres) ;;
    *)
        echo "plate_begin: map units are '${units:-unknown}', not metres; the scale bar and grid need a projected CRS in metres" >&2
        return 1
        ;;
    esac
    eval "$(g.region -g | sed 's/^/PR_/')"
    conv=$(plate_convergence)
    if [ -z "${PLATE_CRS:-}" ]; then
        PLATE_CRS="$(g.proj -g | awk -F= '$1 == "name" { n = $2 } $1 == "srid" { s = $2 } END { printf "%s%s", n, (s ? " (" s ")" : "") }'), metres"
        if [ -n "$conv" ]; then
            PLATE_CRS="$PLATE_CRS; arrow to grid north, true north $(awk -v g="$conv" 'BEGIN { printf "%.1f° %s", (g < 0 ? -g : g), (g < 0 ? "east" : "west") }') of it"
        else
            PLATE_CRS="$PLATE_CRS; arrow to grid north"
        fi
    fi
    wpx=$(awk -v m="$wmm" -v d="$PLATE_DPI" 'BEGIN { printf "%d", m * d / 25.4 + 0.5 }')
    PLATE_LAST_MM=$wmm
    PLATE_BAND=$(pt 4)
    PLATE_SIDE=$(awk -v m="$side" -v d="$PLATE_DPI" 'BEGIN { printf "%d", m * d / 25.4 + 0.5 }')
    # Left: band, figures; top and right: band and a little air (plus the key
    # panel); bottom: band, figures, the scale row and two credit lines.
    PLATE_L=$(pt 44) PLATE_T=$(pt 8) PLATE_B=$(pt 54)
    PLATE_R=$(($(pt 8) + PLATE_SIDE))
    iw=$((wpx - PLATE_L - PLATE_R))
    [ "$iw" -gt "$(pt 72)" ] || { echo "plate_begin: no room for the body (key panel too wide)" >&2; return 1; }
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
    # pixel times margin pixels), so that it covers the whole plate with the
    # image's own aspect.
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

plate_page () {  # plate_page <command...>: run a d.* command over the whole plate
    WIND_OVERRIDE=plate_page env -u GRASS_RENDER_FRAME "$@"
}

plate_text_px () {  # plate_text_px <x> <y> <align> <points> <text>: text at a pixel of the whole plate
    local size
    size=$(awk -v p="$(pt "$4")" -v H="$GRASS_RENDER_HEIGHT" 'BEGIN { printf "%.3f", 100 * p / H }')
    plate_page d.text -p at="$1,$2" align="$3" size="$size" color="$PLATE_INK" \
        font="$PLATE_FONT" text="$5"
}

plate_graph_px () {  # plate_graph_px: d.graph over the whole plate; stdin in pixels ("move x y", "draw x y", "polygon", "x y", ...)
    awk -v W="$GRASS_RENDER_WIDTH" -v H="$GRASS_RENDER_HEIGHT" '
        NF == 3 && ($1 == "move" || $1 == "draw") { printf "%s %.4f %.4f\n", $1, 100 * $2 / W, 100 - 100 * $3 / H; next }
        $1 == "symbol" { $4 = sprintf("%.4f", 100 * $4 / W); $5 = sprintf("%.4f", 100 - 100 * $5 / H); print; next }
        NF == 2 && $1 ~ /^-?[0-9.]+$/ { printf "%.4f %.4f\n", 100 * $1 / W, 100 - 100 * $2 / H; next }
        { print }' | plate_page d.graph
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

plate_legend () {  # plate_legend <title> <legend file> [at=x,y]: on the body, top-left anchor in per cent
    d.legend.vect -b input="$2" at="${3:-3,96}" title="$1" \
        font="$PLATE_FONT" fontsize="$(pt 6.5)" title_fontsize="$(pt 7)" \
        symbol_size="$(pt 7)" fontcolor="$PLATE_INK" bgcolor=255:255:255 \
        border_color=120:120:120 border_width=1
}

plate_side_legend () {  # plate_side_legend <title> <legend file> [points below the frame top]
    # The key in the panel right of the map, top level with the outer border,
    # in a box across the panel. Drawn here rather than by d.legend.vect,
    # which sizes each row from its own text and so spaces rows unevenly:
    # every row is 10 pt, the swatch 9 x 6 pt, the label 6.5 pt. Reads the
    # nine-field rows that plate_legend_row writes. (d.text align= is
    # vertical then horizontal: cl is centred, left-aligned.)
    [ "$PLATE_SIDE" -gt 0 ] || { echo "plate_side_legend: plate_begin was given no key panel" >&2; return 1; }
    local x0 x1 y0 n row i yc sx label sym line fill width
    x0=$((PLATE_L + PLATE_IW + PLATE_BAND + $(pt 10)))
    x1=$((GRASS_RENDER_WIDTH - $(pt 4)))
    y0=$((PLATE_T - PLATE_BAND + $(pt "${3:-0}")))
    n=$(grep -c . "$2")
    sx=$((x0 + $(pt 6)))
    {
        echo "color white"
        printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" "$x0" "$y0" "$x1" "$y0" "$x1" $((y0 + $(pt 14) + n * $(pt 10))) "$x0" $((y0 + $(pt 14) + n * $(pt 10)))
        echo "color 120:120:120"
        echo "width 1"
        printf "move %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\n" "$x0" "$y0" "$x1" "$y0" "$x1" $((y0 + $(pt 14) + n * $(pt 10))) "$x0" $((y0 + $(pt 14) + n * $(pt 10))) "$x0" "$y0"
        i=0
        while IFS='|' read -r label sym _ _ line fill width _ _; do
            yc=$((y0 + $(pt 21) + i * $(pt 10) - $(pt 5)))
            case $sym in
            legend/area)
                echo "color $fill"
                printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" "$sx" $((yc - $(pt 3))) $((sx + $(pt 9))) $((yc - $(pt 3))) $((sx + $(pt 9))) $((yc + $(pt 3))) "$sx" $((yc + $(pt 3)))
                [ "$line" = none ] || {
                    echo "color $line"
                    echo "width 1"
                    printf "move %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\n" "$sx" $((yc - $(pt 3))) $((sx + $(pt 9))) $((yc - $(pt 3))) $((sx + $(pt 9))) $((yc + $(pt 3))) "$sx" $((yc + $(pt 3))) "$sx" $((yc - $(pt 3)))
                }
                ;;
            legend/line)
                echo "color $line"
                echo "width ${width%.*}"
                printf "move %d %d\ndraw %d %d\n" "$sx" "$yc" $((sx + $(pt 9))) "$yc"
                ;;
            *)
                printf "symbol %s %d %d %d %s %s\n" "$sym" "$(pt 6)" $((sx + $(pt 4.5))) "$yc" "$line" "$fill"
                ;;
            esac
            i=$((i + 1))
        done < "$2"
    } | plate_graph_px
    plate_text_px "$sx" $((y0 + $(pt 10))) ll 7 "$1"
    i=0
    while IFS='|' read -r label _; do
        plate_text_px $((sx + $(pt 13))) $((y0 + $(pt 21) + i * $(pt 10) - $(pt 5))) cl 6.5 "$label"
        i=$((i + 1))
    done < "$2"
}

plate_key_canvas () {  # plate_key_canvas <png> <width px> <height px>: a blank image for a key, outside any plate
    # Its region has the image's aspect (saved as plate_key), so that d.text,
    # d.graph and d.legend place and clip against the whole image. The
    # session region is put back at once.
    g.region save=plate_key_saved --overwrite
    g.region n="$3" s=0 e="$2" w=0 res=1 save=plate_key --overwrite --quiet
    g.region region=plate_key_saved
    rm -f "$1"
    PLATE_KEY_ENV="GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=$1 GRASS_RENDER_WIDTH=$2
        GRASS_RENDER_HEIGHT=$3 GRASS_RENDER_TRUECOLOR=TRUE GRASS_RENDER_FILE_READ=TRUE
        WIND_OVERRIDE=plate_key"
    # shellcheck disable=SC2086
    env -u GRASS_RENDER_FRAME $PLATE_KEY_ENV d.erase -f bgcolor=white
}

plate_key () {  # plate_key <png> <title> <legend file> [columns] [width mm]
    # A map's key as an image of its own, for a box under the map: the width
    # of the map (PLATE_WIDTH_MM by default, the width of the last plate
    # otherwise), the rows in columns at a 10 pt pitch, 6.5 pt labels, no box
    # of its own. Same rows and drawing as plate_side_legend.
    local f=$1 title=$2 leg=$3 cols=${4:-1} wmm=${5:-${PLATE_LAST_MM:-$PLATE_WIDTH_MM}}
    local w h n per colw i c r x y label sym line fill width
    n=$(grep -c . "$leg")
    per=$(((n + cols - 1) / cols))
    w=$(awk -v m="$wmm" -v d="$PLATE_DPI" 'BEGIN { printf "%d", m * d / 25.4 + 0.5 }')
    h=$(($(pt 10) + per * $(pt 10)))  # title, then rows centred 14, 24, ... pt down
    colw=$(((w - $(pt 4)) / cols))
    plate_key_canvas "$f" "$w" "$h"
    {
        i=0
        while IFS='|' read -r label sym _ _ line fill width _ _; do
            c=$((i / per)) r=$((i % per))
            x=$(($(pt 2) + c * colw)) y=$(($(pt 14) + r * $(pt 10)))
            case $sym in
            legend/area)
                echo "color $fill"
                printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" "$x" $((y - $(pt 3))) $((x + $(pt 9))) $((y - $(pt 3))) $((x + $(pt 9))) $((y + $(pt 3))) "$x" $((y + $(pt 3)))
                [ "$line" = none ] || {
                    echo "color $line"
                    echo "width 1"
                    printf "move %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\n" "$x" $((y - $(pt 3))) $((x + $(pt 9))) $((y - $(pt 3))) $((x + $(pt 9))) $((y + $(pt 3))) "$x" $((y + $(pt 3))) "$x" $((y - $(pt 3)))
                }
                ;;
            legend/line)
                echo "color $line"
                echo "width ${width%.*}"
                printf "move %d %d\ndraw %d %d\n" "$x" "$y" $((x + $(pt 9))) "$y"
                ;;
            *) printf "symbol %s %d %d %d %s %s\n" "$sym" "$(pt 6)" $((x + $(pt 4.5))) "$y" "$line" "$fill" ;;
            esac
            i=$((i + 1))
        done < "$leg"
    } | awk -v W="$w" -v H="$h" '
        NF == 3 && ($1 == "move" || $1 == "draw") { printf "%s %.4f %.4f\n", $1, 100 * $2 / W, 100 - 100 * $3 / H; next }
        NF == 2 && $1 ~ /^-?[0-9.]+$/ { printf "%.4f %.4f\n", 100 * $1 / W, 100 - 100 * $2 / H; next }
        $1 == "symbol" { $4 = sprintf("%.4f", 100 * $4 / W); $5 = sprintf("%.4f", 100 - 100 * $5 / H); print; next }
        { print }' | env -u GRASS_RENDER_FRAME $PLATE_KEY_ENV d.graph
    env -u GRASS_RENDER_FRAME $PLATE_KEY_ENV d.text -p at="$(pt 2),$(pt 8)" align=ll \
        size="$(awk -v p="$(pt 7)" -v H="$h" 'BEGIN { printf "%.3f", 100 * p / H }')" \
        color="$PLATE_INK" font="$PLATE_FONT" text="$title"
    i=0
    while IFS='|' read -r label _; do
        c=$((i / per)) r=$((i % per))
        env -u GRASS_RENDER_FRAME $PLATE_KEY_ENV d.text -p \
            at="$(($(pt 2) + c * colw + $(pt 13))),$(($(pt 14) + r * $(pt 10)))" align=cl \
            size="$(awk -v p="$(pt 6.5)" -v H="$h" 'BEGIN { printf "%.3f", 100 * p / H }')" \
            color="$PLATE_INK" font="$PLATE_FONT" text="$label"
        i=$((i + 1))
    done < "$leg"
}

plate_raster_key () {  # plate_raster_key <png> <raster> <title> [width mm]: a horizontal colour ramp as an image of its own
    local f=$1 w h
    w=$(awk -v m="${4:-70}" -v d="$PLATE_DPI" 'BEGIN { printf "%d", m * d / 25.4 + 0.5 }')
    h=$(pt 34)
    plate_key_canvas "$f" "$w" "$h"
    # shellcheck disable=SC2086
    env -u GRASS_RENDER_FRAME $PLATE_KEY_ENV d.legend raster="$2" at=38,60,3,97 \
        title="$3" font="$PLATE_FONT" fontsize="$(pt 6.5)" title_fontsize="$(pt 7)" \
        color="$PLATE_INK"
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

plate_coord_px () {  # plate_coord_px <x> <y> <under|left> <value>: a grid value, leading digits small
    # The last three digits of the whole metres (and any decimals) are set at
    # 6.5 pt, the digits before them at 4.5 pt, bottoms aligned: "4824 860".
    # under: centred on x, top at y; left: ending at x, centred on y.
    local x=$1 y=$2 how=$3 v=$4 head tail wh wt cap x0 yb
    head=$(awk -v v="$v" 'BEGIN { split(v, a, "."); i = a[1]; n = length(i); print (n > 3 ? substr(i, 1, n - 3) : "") }')
    tail=${v#"$head"}
    wh=$(awk -v s="$head" -v e="$PLATE_DIGIT_EM" -v p="$(pt 4.5)" 'BEGIN { printf "%d", length(s) * e * p + (length(s) ? p * 0.15 : 0) }')
    wt=$(awk -v s="$tail" -v e="$PLATE_DIGIT_EM" -v p="$(pt 6.5)" 'BEGIN { d = gsub(/\./, "", s); printf "%d", length(s) * e * p + d * 0.37 * p }')
    cap=$(awk -v p="$(pt 6.5)" 'BEGIN { printf "%d", 0.73 * p }')
    # Left of the frame the significant digits are set right-aligned on x,
    # so that an error in the computed widths moves the small digits, never
    # the gap to the frame.
    case $how in
    under)
        x0=$((x - (wh + wt) / 2)) yb=$((y + cap))
        [ -z "$head" ] || plate_text_px "$x0" "$yb" ll 4.5 "$head"
        plate_text_px "$((x0 + wh))" "$yb" ll 6.5 "$tail"
        ;;
    left)
        yb=$((y + cap / 2))
        plate_text_px "$x" "$yb" lr 6.5 "$tail"
        [ -z "$head" ] || plate_text_px "$((x - wt - $(pt 0.6)))" "$yb" lr 4.5 "$head"
        ;;
    esac
}

plate_scale_row () {  # plate_scale_row <length in m> <y px>: bar, ratio and arrow in the bottom margin
    local len=$1 y=$2 x0 seg hgt lab ratio xa
    x0=$PLATE_L
    seg=$(awk -v l="$len" -v W="$PLATE_WIDTH_M" -v w="$PLATE_IW" 'BEGIN { printf "%.3f", l / 4 / W * w }')
    hgt=$(pt 2.2)
    {
        for i in 0 1 2 3; do
            [ $((i % 2)) -eq 0 ] && echo "color $PLATE_INK" || echo "color white"
            awk -v x="$x0" -v s="$seg" -v i="$i" -v y="$y" -v h="$hgt" 'BEGIN {
                printf "polygon\n%.2f %d\n%.2f %d\n%.2f %d\n%.2f %d\n", x + i * s, y, x + (i + 1) * s, y, x + (i + 1) * s, y + h, x + i * s, y + h }'
        done
        echo "color $PLATE_INK"
        echo "width 1"
        awk -v x="$x0" -v s="$seg" -v y="$y" -v h="$hgt" 'BEGIN {
            printf "move %.2f %d\ndraw %.2f %d\ndraw %.2f %d\ndraw %.2f %d\ndraw %.2f %d\n", x, y, x + 4 * s, y, x + 4 * s, y + h, x, y + h, x, y }'
    } | plate_graph_px
    lab=$(awk -v l="$len" 'BEGIN { if (l < 1) printf "%g|%g|cm", 0, l * 100; else if (l >= 1000) printf "%g|%g|km", 0, l / 1000; else printf "%g|%g|m", 0, l }')
    local u=${lab##*|} full mid
    full=$(echo "$lab" | cut -d"|" -f2)
    mid=$(awk -v f="$full" 'BEGIN { printf "%g", f / 2 }')
    plate_text_px "$x0" "$((y + hgt + $(pt 1.5)))" uc 6 "0"
    plate_text_px "$(awk -v x="$x0" -v s="$seg" 'BEGIN { printf "%d", x + 2 * s }')" "$((y + hgt + $(pt 1.5)))" uc 6 "$mid"
    plate_text_px "$(awk -v x="$x0" -v s="$seg" 'BEGIN { printf "%d", x + 4 * s }')" "$((y + hgt + $(pt 1.5)))" uc 6 "$full $u"
    # The ratio holds when the image prints at its nominal width.
    ratio=$(awk -v W="$PLATE_WIDTH_M" -v w="$PLATE_IW" -v d="$PLATE_DPI" 'BEGIN {
        r = W * 1000 / (w / d * 25.4); e = int(log(r) / log(10)) - 2; p = 10 ^ (e < 0 ? 0 : e)
        r = int(r / p + 0.5) * p; s = sprintf("%d", r); o = ""
        while (length(s) > 3) { o = " " substr(s, length(s) - 2) o; s = substr(s, 1, length(s) - 3) }
        printf "1:%s%s", s, o }')
    plate_text_px "$(awk -v x="$x0" -v s="$seg" -v g="$(pt 18)" 'BEGIN { printf "%d", x + 4 * s + g }')" \
        "$((y + hgt))" ll 6.5 "Scale $ratio"
    # North arrow at the right end of the row, under the frame corner. at= is
    # about the centre of the symbol (letter included, some 20 pt tall), so it
    # sits 15 pt below the band: clear of the border above, above the credit.
    xa=$(awk -v l="$PLATE_L" -v w="$PLATE_IW" -v p="$(pt 6)" -v W="$GRASS_RENDER_WIDTH" 'BEGIN { printf "%.2f", 100 * (l + w - p) / W }')
    plate_page d.northarrow at="$xa,$(awk -v t="$PLATE_T" -v h="$PLATE_IH" -v b="$PLATE_BAND" -v p="$(pt 15)" -v H="$GRASS_RENDER_HEIGHT" 'BEGIN { printf "%.2f", 100 - 100 * (t + h + b + p) / H }')" \
        style=1a color="$PLATE_INK" fill_color="$PLATE_INK" fontsize="$(pt 6.5)" width=1
}

plate_frame () {  # plate_frame <credit text> [bar length in m] [tick spacing in m]
    local credit=$1 bar=${2:-} tick=${3:-} v f x y l r t b band
    bar=${bar:-$(plate_bar_length)}
    tick=${tick:-$bar}
    f=$(plate_fmt "$tick")
    l=$PLATE_L r=$((PLATE_L + PLATE_IW)) t=$PLATE_T b=$((PLATE_T + PLATE_IH)) band=$PLATE_BAND
    # On the face, crosses at the grid nodes only; no border, no text.
    d.grid size="$tick" -c -b -t color="$PLATE_INK" width=1
    # The double frame: the band white, a 0.5 pt neatline at the body edge,
    # a 1.2 pt border outside the band, and a tick across the band at every
    # grid value.
    {
        echo "color white"
        printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" $((l - band)) $((t - band)) $((r + band)) $((t - band)) $((r + band)) $t $((l - band)) $t
        printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" $((l - band)) $b $((r + band)) $b $((r + band)) $((b + band)) $((l - band)) $((b + band))
        printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" $((l - band)) $t $l $t $l $b $((l - band)) $b
        printf "polygon\n%d %d\n%d %d\n%d %d\n%d %d\n" $r $t $((r + band)) $t $((r + band)) $b $r $b
        echo "color $PLATE_INK"
        echo "width $(pt 0.5)"
        printf "move %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\n" $l $t $r $t $r $b $l $b $l $t
        for v in $(awk -v a="$PR_w" -v e="$PR_e" -v s="$tick" 'BEGIN { for (k = int(a / s) + 1; k * s < e; k++) printf "%.6f\n", k * s }'); do
            x=$(plate_x "$v")
            printf "move %d %d\ndraw %d %d\nmove %d %d\ndraw %d %d\n" "$x" $((t - band)) "$x" $t "$x" $b "$x" $((b + band))
        done
        for v in $(awk -v a="$PR_s" -v e="$PR_n" -v s="$tick" 'BEGIN { for (k = int(a / s) + 1; k * s < e; k++) printf "%.6f\n", k * s }'); do
            y=$(plate_y "$v")
            printf "move %d %d\ndraw %d %d\nmove %d %d\ndraw %d %d\n" $((l - band)) "$y" $l "$y" $r "$y" $((r + band)) "$y"
        done
        echo "width $(pt 1.2)"
        printf "move %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\ndraw %d %d\n" \
            $((l - band)) $((t - band)) $((r + band)) $((t - band)) $((r + band)) $((b + band)) $((l - band)) $((b + band)) $((l - band)) $((t - band))
    } | plate_graph_px
    # Grid values outside the border: eastings under it, northings left of it.
    # An easting whose label would reach the north arrow (the last 12 pt under
    # the frame) or the plate edge is left out.
    for v in $(awk -v a="$PR_w" -v b="$PR_e" -v t="$tick" -v f="$f" \
        'BEGIN { for (k = int(a / t) + 1; k * t < b; k++) printf f "\n", k * t }'); do
        x=$(plate_x "$v")
        [ $((x + $(pt 16))) -lt $((r - $(pt 12))) ] || continue
        plate_coord_px "$x" "$((b + band + $(pt 2)))" under "$v"
    done
    for v in $(awk -v a="$PR_s" -v b="$PR_n" -v t="$tick" -v f="$f" \
        'BEGIN { for (k = int(a / t) + 1; k * t < b; k++) printf f "\n", k * t }'); do
        plate_coord_px "$((l - band - $(pt 2)))" "$(plate_y "$v")" left "$v"
    done
    # Bottom margin: the scale row, then the credit and the CRS line, which
    # start at the plate edge so that a half-width plate holds them.
    plate_scale_row "$bar" "$((b + band + $(pt 15)))"
    plate_text_px "$(pt 3)" "$((b + band + $(pt 32)))" ul 6 "$credit."
    plate_text_px "$(pt 3)" "$((b + band + $(pt 40)))" ul 6 "$PLATE_CRS."
}
