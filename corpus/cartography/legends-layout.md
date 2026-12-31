# Legends and plate layout in GRASS: the legend file, and where `at=` puts things

`d.legend.vect` builds a vector legend from a **pipe-separated file**, and the file format
is stricter than it looks: the parser indexes fields without checking how many there are,
so a stray comment line brings the module down. All of this was read out of
`display/d.legend.vect/{main.c,draw.c}` and measured on GRASS 8.6.0dev
(`/usr/local/grass86`), including the crashes.

Each style ships one in `corpus/cartography/assets/render/*.legend`, a row per class, written by
`scripts/build_cartography.py`. The render scripts do not draw it: pass it to
`d.legend.vect input=` yourself. One row has one line colour and no dash, so a cased road is a
swatch (casing around ink) and a dashed line is drawn solid.

## The legend file: 9 fields, nothing else

```
Hydro||||||||                                                    <- subtitle row
Surface d'eau [hydro.area]|legend/area|5|lf|0:255:255|191:255:255|1|area|0
```

| field | meaning | verified detail |
|---|---|---|
| 1 label | drawn text | `d.vect` puts `legend_label=`, or the map name, here |
| 2 symbol | any symbol name `icon=` would take | `legend/area`, `legend/line`, `legend/area_curved`, `legend/line_crooked`, or a class glyph |
| 3 size | device pixels | only honoured for `point`/`centroid` rows; otherwise the row takes `symbol_size=` (`draw.c:96-103`) |
| 4 colour type | `lf` or `ps` | `lf` = line+fill (as `d.vect`), `ps` = primary+secondary (as `d.vect.thematic`); anything else warns and draws `lf` |
| 5 feature colour | `r:g:b`, `#hex`, name or `none` | parsed by `G_str_to_color`, so all three spellings work |
| 6 fill colour | idem | |
| 7 line width | number | passed to `D_line_width`, so the 1 px floor applies |
| 8 geometry | `point`, `centroid`, `line`, `area` | decides whether field 3 is honoured |
| 9 count | features | **not drawn** — measured, ink identical for `0` and `12345`. Metadata only |

`separator=` switches the delimiter (pipe, comma, tab, space, eol); `output=` writes the
legend back out as CSV.

### Three ways to crash it

`draw.c:88-90` reads the layout pass with:

```c
tokens = G_tokenize(buf, sep);
size = atof(tokens[2]);
type_str = G_store(tokens[7]);
```

with no check on the token count. So a line with fewer than 8 fields — a `#` comment, a
blank line, a two-field "header" — reads out of bounds: **SIGSEGV** (`rc=139`, measured for
all three). The consequences:

* **no comments and no blank lines in a legend file.** Document it in the script header
  instead; that is why the shipped `.legend` files are pure data;
* every row needs all 9 fields, even the ones you do not use (`none`, `0`);
* with `-b` the module walks the file **twice** (a layout pass with `do_bg=1`, then the real
  one — `main.c:274-283`), so a bad row dies before anything is drawn.

### Subtitle rows

A row is treated as a group subtitle when it contains six separators in a row:

```c
snprintf(sub_delim, sizeof(GNAME_MAX), "%s%s%s%s%s%s", sep, sep, sep, sep, sep, sep);
```

Note the bug: `sizeof(GNAME_MAX)` is `sizeof(int)`, four bytes, so on this build the needle
is really **three pipes**. Write a subtitle as `Group name` followed by empty fields
(`Hydro||||||||`), and keep every data field non-empty so no data row can contain `|||`.
Subtitles render in `sub_font`/`sub_fontsize`.

### Never export `GRASS_LEGEND_FILE`

`d.vect` opens that variable and **appends one row per run** (`display/d.vect/legend.c:29-90`
— the row is exactly the 9 fields above, with the geometry name from the pass and the
primitive count at the end). Export it across a script and it becomes a growing pile of
duplicate rows; measured: 40 `d.vect` calls → 40 rows, 155 calls → 154 rows. Pass the file
with `input=` and let the appended row go to the bit bucket. `-s` keeps a pass out of the
legend entirely.

## `d.legend.vect` options

| option | type | default |
|---|---|---|
| `at=` | percentage, `[0,0]` lower left | `10,40` |
| `columns=` | integer | 1 |
| `title=` / `title_font=` / `title_fontsize=` | text, name, 1-360 | - |
| `sub_font=` / `sub_fontsize=` | name, 1-360 | - |
| `symbol_size=` | integer, device pixels | 20 |
| `font=` / `fontsize=` | name, **float** | `fontsize` 12 |
| `fontcolor=`, `bgcolor=`, `border_color=`, `border_width=` | colour, colour, colour, number | white, black, black, 2 |
| `-b` | - | draw the background box (the module then parses the file twice) |

Layout, from the same source: rows split into `columns` groups of
`ceil(item_count / columns)`; a row is as tall as the taller of its symbol and its text;
the symbol column is as wide as the largest symbol; 10 px between symbol and label and 10 px
margins. So a 177-row legend with `columns=2` breaks at row 89, and one big symbol in the
file widens every row.

## Raster legends (`d.legend`)

For a banded hypsometric table the useful options are `use=` (draw only these category
values), `range=min,max` (show a slice of the range), `label_values=`/`label_step=` (which
ticks get text), `digits=`, `units=meters`, `title=`/`title_fontsize=`, and `at=` (same
percentage convention, "size and placement"). `labelnum=` (2-100, default 5) only matters
for a smooth gradient. Colours: `color=` text, `bgcolor=` box, `border_color=` frame.
`r.colors -e`/`-g`/`-a` rescale values and so break the band-to-altitude tie a standard
defines — see `cartography/colour-tables`.

## Where `at=` actually puts things

Measured on a 400×400 frame (bounding box of non-white ink):

| call | ink lands |
|---|---|
| `d.northarrow at=0,0` | x 0-8, y 343-399 — lower-left, `[0,0]` really is **bottom** left |
| `d.northarrow at=100,100` | x 382-399, y 0-35 — upper-right, inside the frame |
| `d.barscale at=0,100` | bar spans x 10-268, y 9-19 |
| `d.barscale at=0,0` / `at=100,*` | **nothing on the plate** — it is drawn off-frame; keep the second value ≥ ~5 and the first small |
| `d.legend.vect at=0,0` / `at=100,100` | nothing on the plate — the box grows from the anchor, so give it room (the shipped scripts use `at=2,25`) |

### Pitfall: `d.legend.vect` spaces rows by their own text

Each row advances by the larger of the symbol size and the height of that row's label box
(`display/d.legend.vect/draw.c:219-228`: `offs_y += max(symb_h, text_h) + row_ind`), and
`D_get_text_box` measures the ink of the string, so a label with a descender, a comma or a
superscript (`g`, `,`, `m²`) is taller than one without. On a six-row key at 6.5 pt with
7 pt symbols, rows without descenders sat visibly closer than the rest. Two ways out:

* give `symbol_size=` more than the tallest label box (about 1.3 × `fontsize=` covers
  descenders and superscripts; TODO verify), so every row advances by the symbol size; or
* draw the key yourself at a fixed pitch: swatches with `d.graph` (`polygon`, `symbol`),
  labels with `d.text align=cl`. `assets/frame/plate.sh` does this in `plate_side_legend`.

### Pitfall: `d.barscale length=` is an integer, so short bars vanish

`main()` reads `length=` with `atof()`, but `draw_scale()` takes `int length`
(`display/d.barscale/draw_scale.c:60`) and prints the label with `"%d %s"`. A fractional
length is truncated, and `0` means "pick a length automatically". Measured with GRASS
8.7.0dev on a 400×400 frame over a region 1.5 m wide:

| call | ink |
|---|---|
| `length=0.5 units=meters` | **nothing** |
| `length=1 units=meters` | bar x 29-280 |
| `length=2 units=meters` | bar x 29-400, runs off the frame |
| `length=50 units=centimeters` | bar x 29-400, runs off the frame, no label in the ink box |

So a plate under a few metres across (a target close-up, a lab bench) cannot get its bar
from `d.barscale`; the centimetre case is wrong as well (cause not traced, TODO verify).
Draw the bar yourself with `d.graph` in **frame percent** (see the next pitfall for why not
`-m`): alternate filled `polygon`s for the segments, a white box behind, the label with
`d.text`. Keep the label **above** the bar: with `text_position=over` and a large
`fontsize`, `d.barscale`'s own label overprints the bar.

### Pitfall: `d.graph -m` reads map coordinates in single precision

`display/d.graph/do_graph.c` parses every coordinate with `sscanf(..., "%f %f")` into
`float`. A float has 24 bits of mantissa: at a UTM northing of 4.8 × 10⁶ m that is a step of
0.5 m, so anything smaller collapses. Measured on a 400×400 frame, the same 1 × 0.1 m
`polygon` drawn with `d.graph -m`:

| region | ink |
|---|---|
| northing 1000-1002 | x 100-300, y 280-300 — correct |
| northing 4824851-4824853 | **nothing** — the 0.1 m height rounds to zero |

No error, rc 0. In projected CRSs with large false northings (UTM, Lambert-93), use
`d.graph` without `-m` — coordinates in percent of the frame, `[0,0]` lower left — and
convert map to percent yourself in double precision.

### Pitfall: computing coordinates in `awk` loses digits too

The usual shell glue has the same trap one level up: awk's `print` formats numbers with
`OFMT`/`CONVFMT`, default `%.6g`, so `awk 'BEGIN { print 4824842 + 0.85 }'` prints
`4.82484e+06`. Every coordinate a script passes to a `d.*` module — bar origins, legend
anchors, region edges — must go through `printf "%.6f"`. In one plate script this rounding
put the scale bar and its labels 2 m below the map.

`d.text` takes `at=` in the same percentage space (`align=` picks which corner of the text
sits on it) or `-p` for pixels with `[0,0]` at the **top left**, or `-g` for map coordinates
— the one module where you can choose the space you think in.

## Flags worth knowing (all from `--help` on this build)

| module | flags |
|---|---|
| `d.legend` | `-v` no category labels, `-c` no category numbers, `-t` ticks at labels, `-n` skip categories without a label, `-s` smooth gradient, `-f` flip the legend, `-d` add a histogram to the smooth legend, `-b` background, `-l` logarithmic scale |
| `d.legend.vect` | `-b` background box (parses the file twice) |
| `d.barscale` | `-f` feet/miles, `-t` bar without text, `-n` draw a north symbol with it |
| `d.northarrow` | `-t` symbol without text, `-w` keep the letter horizontal when the arrow is rotated, `-r` rotation in radians |
| `d.erase` | `-f` remove all frames as well as erasing |

For a **banded** table, `-s`/`-d`/`-l` are the wrong direction: they turn hard bands into a
ramp or rescale the values, which is exactly what a hypsometric standard forbids
(`cartography/colour-tables`). A banded legend usually wants `use=` plus `-t`.

Other display furniture, now measured in `cartography/output-composition`: `d.grid`
(graticules, `direction=n-s|e-w|both`), `d.colortable` (the ink collar, which fills the whole
canvas unless put in a `GRASS_RENDER_FRAME` band), `d.mon start=cairo|png|ps|html` with
`width`/`height`/`resolution`/`output` (and `-u --overwrite` to continue an existing file),
`d.redraw`, `d.frame` (records rectangles for the wxGUI only — headless its geometry is not
applied), `d.out.file` (writes nothing on this build), and relief via `r.relief` +
`d.shade brighten=` or `r.blend percent` (whose `-c` is broken here by the local
`r.composite` addon). None of them is used by the shipped scripts, which draw a stack of images
with `GRASS_RENDER_IMMEDIATE` + `GRASS_RENDER_FILE_READ=TRUE` and blend it with `g.pnmcomp`.

## A plate, end to end

`px_pt` is the helper of `cartography/grass-styling`, and `relief`, `road` and `place` stand for
your own maps:

```bash
export GRASS_RENDER_IMMEDIATE=png GRASS_RENDER_WIDTH=1500 GRASS_RENDER_HEIGHT=1200 DPI=150
export GRASS_RENDER_FILE=plate.png GRASS_RENDER_FILE_READ=TRUE
d.erase -f
d.vect map=relief type=area fill_color=234:220:193 color=none   # body of the map
d.vect map=road type=line color=26:26:26 width=$(px_pt 1.1)
d.vect map=place type=point size=0 attribute_column=name label_size=$(px_pt 6) -s
d.legend.vect -b input=render_ign_classique.legend at=2,25 \
               title="Plan IGN (BD TOPO), style «classique»" font=DejaVuSans fontsize=$(px_pt 8)
d.barscale at=2,8 units=kilometers segment=4 style=mixed_checker color=26:26:26 bgcolor=none
d.northarrow at=94,90 style=1a color=26:26:26 fontsize=$(px_pt 9)
d.text -b size=1.4 align=ll at=2,2 color=60:60:60 text="style ign_classique - 150 dpi"
```

Every `d.*` line is a separate process: order is z-order, and with
`GRASS_RENDER_IMMEDIATE` set, point `GRASS_RENDER_FILE` at the same file for every call of
one plate **and set `GRASS_RENDER_FILE_READ=TRUE`** — otherwise each call re-creates that file
from nothing and the plate ends up as its last `d.text`. See `cartography/output-composition`
for the measurements and for why this also rules out rendering the plate straight to `.pdf`.

## Check it yourself

```bash
sed -n '78,110p'   ~/dev/grass/display/d.legend.vect/draw.c   # tokens[2]/tokens[7], no count check
sed -n '70,80p'    ~/dev/grass/display/d.legend.vect/draw.c   # sub_delim and the sizeof(GNAME_MAX) slip
sed -n '268,285p'  ~/dev/grass/display/d.legend.vect/main.c   # the two-pass draw with -b
sed -n '25,95p'    ~/dev/grass/display/d.vect/legend.c        # the row d.vect appends
d.legend.vect --help; d.legend --help; d.barscale --help; d.northarrow --help
```
