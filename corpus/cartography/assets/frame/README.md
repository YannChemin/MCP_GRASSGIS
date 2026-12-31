# Map frame helper (`plate.sh`)

A sourced shell helper that draws the frame of a GRASS map plate after the conventions of IGN paper
maps: the body at its printed size in a double frame with grid ticks in the band, grid values outside
with their leading digits small, the scale as a bar and as a ratio, the north arrow, the grid
convergence and the credit in the bottom margin, and the key in a panel of its own right of the map.
The national styles in `assets/render/` style the map's content; this draws everything around it.
Each GRASS rule it applies is a measured pitfall of the stock modules (see
`cartography/output-composition`, `legends-layout`, `type-labels`). `check_plate.sh` renders test
plates and checks where the ink lands.

## Use

```bash
grass ~/grassdata/<project>/report_maps --exec bash -c '
set -eu
. "$GRASSGIS/corpus/cartography/assets/frame/plate.sh"
g.region raster=ortho@PERMANENT res=0.10 -a
plate_begin map.png 249 80                     # file, printed width mm (300 dpi), key panel mm
d.rast map=ortho@PERMANENT
d.vect map=roads color=26:26:26 width="$(pt 0.8)"
plate_frame "Orthophoto, 13 October 2026, 0.10 m"   # frame, grid, scale, arrow, credit
plate_legend_row "road" line 26:26:26 none "$(pt 0.8)" > key.txt
plate_legend_row "outside the survey" area 120:120:120 255:255:255 >> key.txt
plate_side_legend "Key" key.txt                # in the panel, level with the frame top
plate_end                                      # before any other rendering in this shell
'
```

Where the key goes depends on the layout:

| layout | plate | key |
|---|---|---|
| single map, landscape page | `plate_begin map.png 249 <panel mm>` | `plate_side_legend`, in the panel right of the map |
| single map, portrait page | full text width, `plate_begin map.png 162` | `plate_key` / `plate_raster_key`: an image of its own, set in a box under the map by the document |
| pair of maps side by side | half width each | one key image per map, the two in one box under the pair |
| none of these possible | any | `plate_legend` on the body |

On a portrait page a key on the body costs map area and a panel costs map width, so the map takes the
whole text width and the key goes below it.

| function | does |
|---|---|
| `pt <points>` | device pixels for a size in points at `PLATE_DPI` (default 300) |
| `plate_begin <png> [mm] [panel mm]` | sizes the plate (`mm × dpi / 25.4` wide, body height from the region's aspect, the panel taken from the width), erases it, sets the body `GRASS_RENDER_FRAME`, saves regions `plate_body` and `plate_page` in the current mapset, sets `PLATE_CRS` with the grid convergence; refuses a CRS not in metres |
| `plate_frame <credit> [bar m] [tick m]` | crosses at the grid nodes on the face; the double frame and the ticks; eastings and northings; the scale row (bar, `Scale 1:N`, north arrow); credit and CRS lines |
| `plate_legend_row <label> <area\|line\|point\|box> <ink> <fill\|none> [width]` | one valid 9-field legend row on stdout |
| `plate_side_legend <title> <file> [pt down]` | the key in the panel: 10 pt rows, 9 × 6 pt swatches, 6.5 pt labels, white box, grey border |
| `plate_key <png> <title> <file> [columns] [mm]` | the key as an image of its own, as wide as the last plate (or `mm`), rows in columns at a 10 pt pitch, for a box under the map |
| `plate_raster_key <png> <raster> <title> [mm]` | a horizontal colour ramp as an image of its own (`d.legend`, 70 mm by default) |
| `plate_key_canvas <png> <w px> <h px>` | a blank image whose region has its aspect, for drawing a key outside any plate (used by the two above) |
| `plate_legend <title> <file> [x,y]` | `d.legend.vect -b` on the body, same type sizes |
| `plate_raster_legend <raster> <title> [b,t,l,r]` | `d.legend -b` in the same dress |
| `plate_page <d.* command…>` | run a display module over the whole plate (no frame, page region) |
| `plate_end` | unsets `GRASS_RENDER_FRAME` and `GRASS_RENDER_FILE` |

Settings (environment, before sourcing): `PLATE_DPI`, `PLATE_WIDTH_MM` (160), `PLATE_INK`
(`26:26:26`), `PLATE_FONT` (`DejaVuSans`), `PLATE_DIGIT_EM` (0.69, see below), `PLATE_CRS` (default
from `g.proj -g`: name, SRID and, for UTM, the convergence at the region centre).

## What follows IGN practice

- **Furniture in the margin.** The face carries the map and the grid crosses only; scale, arrow,
  coordinates, credit and key are outside the frame, as on IGN sheets.
- **Double frame.** A 0.5 pt neatline at the body edge, a 1.2 pt border 4 pt outside it, and a tick
  across the band at every grid value.
- **Grid values with small leading digits.** `4824 860` is set with `4824` at 4.5 pt and `860` at
  6.5 pt, bottoms aligned, so the digits that change from line to line are the ones read.
- **Scale twice.** A four-segment bar with `0`, half and full length under it, and the ratio
  (`Scale 1:770`, three significant figures). The ratio holds only if the image prints at its
  nominal width; check the printed size (`pdfimages -list` gives 300 ppi at nominal size).
- **North.** The arrow points to grid north, and the CRS line states the grid convergence for UTM
  (γ = atan(tan(λ − λ₀) sin φ) at the region centre), e.g. `true north 1.9° west of it`. IGN also
  gives the magnetic declination; that needs a field model and is not drawn.
- **Key apart.** A panel right of the map, in its own box, as on the IGN legend block.
- **Hydrography** (in the calling script, not the helper): the `fr_ign25` water ink, 63:134:190,
  for shorelines (`grass_mapstyle(cls="hydro.area")`).

The sizes (line weights, band, type) are chosen for a report page and are not taken from an IGN
layout specification (TODO verify against the Type 2010 sheet).

## What it avoids, and why

| stock behaviour | consequence | in the helper |
|---|---|---|
| `d.barscale length=` is an `int` | no bar under one unit; wrong centimetre bar | bar drawn with `d.graph` |
| `d.graph -m` parses `float` | sub-metre shapes vanish at UTM northings | per cent coordinates, computed in double precision |
| awk `print` uses `%.6g` | `4824842.85` prints `4.82484e+06` | every coordinate through `printf` |
| `d.text`, `d.graph`, `d.northarrow` count from and clip to the map rectangle | margin furniture moves, is cut, or vanishes | drawn under `WIND_OVERRIDE=plate_page` with no frame (`plate_page`) |
| `d.grid` labels print inside the frame | coordinates over the data | `d.grid -c -b -t`; frame and values drawn by the helper |
| `d.northarrow at=` is near the symbol's centre, about 20 pt tall | at the frame corner it covers the border | set 15 pt below the band, at the end of the scale row |
| `d.legend.vect` advances each row by the larger of the symbol size and that row's text box (`display/d.legend.vect/draw.c:219-228`), and the box grows with descenders, commas and superscripts | rows unevenly spaced | `plate_side_legend` draws the key itself at a fixed pitch |
| `d.text align=` is vertical then horizontal | `lc` is lower-centre, not left-centred | `cl` for left-aligned, vertically centred labels |
| digit widths: the font file says 0.636 em; `d.text` sets DejaVu Sans digits 0.69 of the size apart (ten-digit strings, 4.5 and 6.5 pt) | computed label widths 8 % short | `PLATE_DIGIT_EM=0.69`; northings right-aligned on the frame side |
| an exported `GRASS_RENDER_FRAME` persists | the next image draws into the old body rectangle | `plate_end` |
| a comment or blank row in a legend file | `d.legend.vect` segfaults | rows written only by `plate_legend_row` |

Bar length when none is given: 1, 2 or 5 × 10ⁿ metres nearest below a fifth of the body width.

## Check

```bash
bash $GRASSGIS/corpus/cartography/assets/frame/check_plate.sh
```

Fifteen checks on throwaway projects (EPSG:32631, EPSG:4326): the sub-metre bar is drawn in the
bottom margin (a solid run of 40 px or more, which no label makes); eastings, northings and credit are
in their margins and nothing is cut at the right edge; the outer border and the neatline span the
frame; on a wide plate the credit starts at the plate edge and the northings end before the border;
the key is drawn in its panel with its four rows evenly spaced (1 px allowed); a key image is as wide
as the map (1890 px for 160 mm) with its rows evenly spaced; a render after
`plate_end` fills its image; a latitude-longitude project is refused. Measured with GRASS 8.7.0dev.

## Limits

- Projected CRS in metres only; the bar and the grid are in metres; the convergence only for UTM.
- One key per panel call; a second one needs the points-down argument.
- One plate per `plate_begin`; panels in one image need `GRASS_RENDER_FRAME` per panel
  (`cartography/output-composition`, frames).
