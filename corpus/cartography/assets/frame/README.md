# Map frame helper (`plate.sh`)

A sourced shell helper that draws the frame of a GRASS map plate: body at its printed size, coordinates
outside the border, a segmented scale bar with its label above it, a north arrow, a credit line and
white-boxed legends, the same on every plate of a document. The national styles in `assets/render/`
style the map's content; this draws everything around it. Each rule it applies is a measured pitfall
of the stock modules (see `cartography/output-composition`, `legends-layout`, `type-labels`).
`check_plate.sh` renders test plates and checks where the ink lands.

## Use

```bash
grass ~/grassdata/<project>/report_maps --exec bash -c '
set -eu
. "$GRASSGIS/corpus/cartography/assets/frame/plate.sh"
g.region raster=ortho@PERMANENT res=0.10 -a
plate_begin map.png 160                        # file, printed width in mm (300 dpi)
d.rast map=ortho@PERMANENT
d.vect map=roads color=26:26:26 width="$(pt 0.8)"
plate_frame "Orthophoto, 13 October 2026, 0.10 m"   # grid, bar, arrow, coordinates, credit
plate_legend_row "road" line 26:26:26 none "$(pt 0.8)" > key.txt
plate_legend_row "outside the survey" area 120:120:120 255:255:255 >> key.txt
plate_legend "Key" key.txt 3,96                # after the frame: crosses stay off the key
plate_end                                      # before any other rendering in this shell
'
```

| function | does |
|---|---|
| `pt <points>` | device pixels for a size in points at `PLATE_DPI` (default 300) |
| `plate_begin <png> [mm]` | sizes the plate (`mm × dpi / 25.4` wide, body height from the region's aspect), erases it, sets the body `GRASS_RENDER_FRAME`, saves regions `plate_body` and `plate_page` in the current mapset; refuses a CRS not in metres |
| `plate_frame <credit> [bar m] [tick m]` | `d.grid -c -t`, the scale bar, the north arrow, eastings and northings in the margin, credit and CRS lines |
| `plate_legend_row <label> <area\|line\|point\|box> <ink> <fill\|none> [width]` | one valid 9-field `d.legend.vect` row on stdout |
| `plate_legend <title> <file> [x,y]` | `d.legend.vect -b`, 6.5 pt text, white box, grey border |
| `plate_raster_legend <raster> <title> [b,t,l,r]` | `d.legend -b` in the same dress |
| `plate_end` | unsets `GRASS_RENDER_FRAME` and `GRASS_RENDER_FILE` |

Settings (environment, before sourcing): `PLATE_DPI`, `PLATE_WIDTH_MM` (160), `PLATE_INK`
(`26:26:26`), `PLATE_FONT` (`DejaVuSans`), `PLATE_CRS` (default from `g.proj -g`: name and SRID).

## What it avoids, and why

| stock behaviour | consequence | in the helper |
|---|---|---|
| `d.barscale length=` is an `int` | no bar under one unit; wrong centimetre bar | bar drawn with `d.graph` in frame percent |
| `d.graph -m` parses `float` | sub-metre shapes vanish at UTM northings | percent coordinates, computed in double precision |
| awk `print` uses `%.6g` | `4824842.85` prints `4.82484e+06` | every coordinate through `printf "%.6f"` |
| `d.text -p` counts from and clips to the map rectangle | margin text moves, is cut, or vanishes | margin text under `WIND_OVERRIDE=plate_page` |
| `d.grid` labels print inside the frame | coordinates over the data | `d.grid -t`; labels drawn in the margin |
| `d.northarrow at=` is a percentage | on a short or wide plate the arrow is cut | anchored 10 pt in and 16 pt down from the corner |
| an exported `GRASS_RENDER_FRAME` persists | the next image draws into the old body rectangle | `plate_end` |
| a comment or blank row in a legend file | `d.legend.vect` segfaults | rows written only by `plate_legend_row` |

Bar length when none is given: 1, 2 or 5 × 10ⁿ metres nearest below a fifth of the body width.

## Check

```bash
bash $GRASSGIS/corpus/cartography/assets/frame/check_plate.sh
```

Nine checks on two throwaway projects (EPSG:32631, EPSG:4326): the sub-metre bar is drawn (a solid
run of 40 px or more, which labels and ticks do not make), eastings, northings and credit are in
their margins, nothing is cut at the right edge, on a wide plate the credit starts at the plate edge
and the northings end before the frame line, a render after `plate_end` fills its image, and a
latitude-longitude project is refused. Each check was run against a copy of the helper with the
corresponding fix removed (`d.graph -m` bar, no `WIND_OVERRIDE`, `plate_end` keeping the frame), and
fails there. Measured with GRASS 8.7.0dev.

## Limits

- Projected CRS in metres only; the bar and the grid are in metres.
- North arrow points to grid north; there is no convergence correction.
- `d.legend.vect` spaces rows unevenly on some plates (not investigated, TODO verify).
- One plate per `plate_begin`; panels in one image need `GRASS_RENDER_FRAME` per panel
  (`cartography/output-composition`, frames).
