# Type and labels in GRASS: pixels, percentages, and one pass for text

Two text systems live in this build and they do not share units. `d.vect` labels are sized
in **device pixels**, `d.text` in **percent of frame height**; the standards state point
sizes at print scale. Everything below was read out of `--help`, the module JSON, or a
scratch run on GRASS 8.6.0dev (`/usr/local/grass86`).

Reach the style side with `grass_mapstyle(cls=…)` (the class table has `ink_rgb`,
`width_pt`, `glyph`, …) and `grass_mapstyle(standard=…)` for who prescribes the lettering.

## `d.vect` label options, with this build's types

| option | type | default | note |
|---|---|---|---|
| `attribute_column=` | name | - | the column drawn as the label |
| `label_layer=` | string | `1` | labels from a **different** layer than the geometry |
| `label_size=` | **integer** | 8 | device pixels |
| `label_color=` | colour | `red` | |
| `label_bgcolor=` | colour | `none` | behind the glyph |
| `label_bcolor=` | colour | `none` | outline around the glyph — the halo |
| `font=` | name | - | a fontcap name or the path of a font file; see the last section |
| `encoding=` | name | - | TrueType charset |
| `xref=` / `yref=` | left/center/right · top/center/bottom | `left`/`center` | justification of the label at the feature |
| `minreg=` / `maxreg=` | float | - | draw only while the region's average extent is inside this window: the scale-dependency mechanism |
| `size=` | float | 5 | the **symbol**, not the text — `size=0` draws the label with no glyph |
| `rotation_column=` | name | - | rotates the **symbol** only; there is no per-feature label rotation |

Verified behaviours:

* `label_size=0` removes the text (1 ink pixel vs 296 for the same call at 14);
* `color=none fill_color=none width=0 attribute_column=…` draws **labels with no geometry**
  (measured: identical ink to the same call with no fill and no stroke) — the cheap way to
  add a text-only pass;
* the label column has to exist, and its values have to be there: a column named by
  `attribute_column=` that is **absent** from the layer-1 table is a hard error, once per
  drawn feature — `ERROR: Unable to open select cursor: 'select name from <spec> where cat =
  N'`, rc 1, after the geometry of that call was already drawn. A column that exists but is
  **empty** says nothing at all: rc 0, no message, and in immediate mode not even an output
  file, because no draw call reaches the driver (`d.vect map=sa type=point
  attribute_column=name label_size=10` on 100 areas with `name` all NULL: 0 ink px);
* labels follow the geometry `type=` selects: with `type=point`, a map that holds only areas
  draws no text, whatever its table holds;
* `label_bcolor=0:0:0` around white glyphs adds a dark outline (329 outline pixels on a
  18 px label, none without the option), so `d.vect` labels *do* have a one-colour halo;
* there is no curved or along-line labelling, no label collision engine and no
  `label_placement` option in this `d.vect` (its full interface is 32 parameters and 7
  flags). A label on a line or area goes at the **middle vertex** of its coordinate list
  and stays horizontal — `show_label_line()` in `display/d.vect/label.c` averages the two
  coordinates of a 2-vertex line, otherwise picks `Points->n_points / 2`, and hands that
  point to `show_label()`. Long rivers and roads therefore need their own label points.

## Paper sizes are points, screens are pixels

```bash
DPI=150
px_pt() { awk -v v="$1" -v d="$DPI" 'BEGIN{w=v/72*d; printf "%d", (w<1&&w>0)?1:int(w+0.5)}'; }
d.vect map=spec type=point size=0 attribute_column=name \
       label_size=$(px_pt 6.0) label_color=20:20:20 font=DejaVuSans
```

`label_size` is an integer, so a 6 pt label at 96 dpi (8 px) and at 150 dpi (12.5→13 px)
are different renderings of the *same* standard. The shipped render scripts keep every size in
points and convert when they run, from `MS_DPI`. Below about 5 pt at 150 dpi, the sizes in a
scheme are no longer separable.

## Names with a halo: `v.label` and `d.labels`

The shipped scripts do not use `d.vect` labels. `ms_label` writes a label file with `v.label`
and draws it with `d.labels`.
Three things to know, read in `display/d.labels/do_labels.c` and measured:

* **`size=` is in map units**, and the text is set at 100 dots per 72 points. For a size of
  `p` points: `size = p × 0.72 × DPI / 72 × (n - s) / GRASS_RENDER_HEIGHT`.
* **`highlight_width=` is a whole number of map units, not pixels.** The halo is made of copies
  shifted by 1, 2, … `highlight_width` map units. On a 1:2 500 sheet that gives detached ghost
  letters around the name, and at 1:1 000 000 the shift is far below a pixel and there is no
  halo at all. So the option only works near one map unit per pixel.
* The scripts therefore draw the halo themselves: they rewrite the label file so that 24 copies
  of each name in the halo colour, 0.9 pt away and half that, come before all the names. One
  `d.labels` call draws both, and no halo covers a neighbouring name.

## Getting labels on top, and out of the legend

`d.vect` draws geometry and text in the same call, so the last call wins. Keep the names in
point maps of their own and draw them last, as the shipped scripts do with one map per kind of
name (`spec_label_city`, `spec_label_hydro`). With `d.vect`:

```bash
d.vect map=road type=line color=26:26:26 width=$(px_pt 1.1)                  # geometry
d.vect map=place type=point size=0 attribute_column=name \
       label_size=$(px_pt 6.0) -s                                            # text, -s: not in the legend
```

`-s` matters: without it the text pass appends its own row to the legend file. Label
features need their own point geometry — a label attached to a line has nothing to sit on
in GRASS.

## Type that varies by attribute

A standard that sizes city names by population, or sets water bodies in blue italic, costs
**extra calls, not extra options**: this `d.vect` has `size_column=` for symbols and
`width_column=` for lines, but **no column-driven label size**, and no italic or slant
option (an italic look means naming a font whose face is italic). So a three-tier
settlement hierarchy is three passes, and the tiers have to be real SQL bands:

```bash
while read -r band size; do
  d.vect map=place type=point where="$band" size=0 \
         attribute_column=name label_size=$size label_color=26:26:26 xref=center -s
done <<'BANDS'
cat >= 200000    10
cat >= 50000     8
1 = 1            6
BANDS
```

Same for colour-coded lettering (blue water names, green wood names, brown relief names):
one call per class, in the standard's order, each with its own `label_color=`. `-s` keeps
those text-only passes out of the legend. The shipped scripts do the same with up to 13 kinds of
name, each with the font, size and ink its standard gives.

## Plate text (`d.text`)

Frame furniture — map name, sources, inset captions — belongs in `d.text`, which sizes
letters as a **percentage of frame height** (`size=`, 0-100, default 5), so it comes out
the same on every frame size:

```bash
d.text -b size=1.6 font=DejaVuSans color=40:40:40 align=ll at=2,2 \
       text="Source: IGN BD TOPO, style ign_classique"
```

| option | meaning on this build |
|---|---|
| `at=` | percentage, `[0,0]` is **lower left** |
| `line=` | 1-1000, screen line instead of `at=` |
| `align=` | `ll lc lr cl cc cr ul uc ur` (the 9-point anchor) |
| `rotation=` | degrees counter-clockwise (`-r` switches to radians) |
| `linespacing=` | default 1.25 |
| `color=`, `bgcolor=` | ink and box behind the text; `-b` is **bold**, not a background |
| `-p` / `-g` | give `at=` in pixels (`[0,0]` top left) or in map coordinates |
| `path=` / `charset=` | a font file directly, and the TrueType encoding |

So a plate usually mixes both: `label_size=$(px_pt 6)` for feature names that must scale
with print resolution, `d.text size=1.6` for furniture that must scale with the sheet.
`d.legend`/`d.legend.vect` sizes are their own story — see `cartography/legends-layout`.

### Pitfall: `d.text` places, sizes and clips against the map rectangle, not the frame

`d.text` takes its window from `D_get_dst()` (`display/d.text/main.c:301`): the **current
region fitted to the frame by its aspect ratio**, not the frame. Three things follow, all
silent (rc 0, no warning):

* `-p at=x,y` counts pixels from that rectangle's corner (`*x = e + win.l`,
  `get_coordinates()`), not from the image's;
* `size=` is a percentage of that rectangle's height;
* the text is **clipped to the rectangle**, and a string whose anchor falls outside it is
  not drawn at all.

Measured with GRASS 8.7.0dev on a 1000×400 cairo frame, a 100×100 m region (so the map
rectangle is x 300-700), `d.text -p size=6.25 font=DejaVuSans text=4824852.5`:

| call | ink bounding box |
|---|---|
| `at=0,200 align=ll` | x 301-450 — starts at the rectangle, not at x 0 |
| `at=100,200 align=ll` | x 401-550 |
| `at=450,200 align=ll` | **nothing** — anchor at x 750, outside the rectangle |
| `at=100,200 align=lr` | x 301-396 — cut at the rectangle's left edge |
| `at=500,200 align=cc` | **nothing** |

So margin text — coordinate labels, a credit line under the body — moves, is cut, or
vanishes whenever the region and the image differ in aspect, which is exactly the case once
the map body sits in an inner `GRASS_RENDER_FRAME` with margins round it. The cure is a
region with the **image's** aspect for the `d.text` calls only, through `WIND_OVERRIDE`,
which leaves the session region alone:

```bash
# Body region grown by the margins (in metres: margin px x metres per px), saved once.
g.region save=plate_body --overwrite
g.region n=$N_PAGE s=$S_PAGE e=$E_PAGE w=$W_PAGE save=plate_page --overwrite
g.region region=plate_body
WIND_OVERRIDE=plate_page env -u GRASS_RENDER_FRAME \
    d.text -p at=$X,$Y align=uc size=$SIZE font=DejaVuSans text="722850"
```

Same frame and text under a `WIND_OVERRIDE` region of 250×100 m (the frame's aspect):
`at=0,200 ll` → x 1-150, `at=500,200 cc` → x 424-573 (centred: `draw_text()` pads the
measured width by 0.2 × size), `at=990,200 lr` → x 837-986, `at=450,200 ll` → x 451-600;
`g.region -g` afterwards still shows the session region. With that, `d.text`'s own
`align=` centring and right alignment are correct; no outside text measurement is needed.

## Fonts: fontcap names, and the silent fallback to `romans`

`font=` is **not** a fontconfig family name: it is the path of a font file, or a name from the GRASS
font configuration file, `$GISBASE/etc/fontcap` (or the file named by `GRASS_FONT_CAP`,
`lib/driver/parse_ftcap.c:80-88`). One line per font, `|`-separated
(`name|long name|type|path|face index|encoding|`), and `type` is `0` for GRASS stroke fonts
(the `.hmp` files in `$GISBASE/fonts`) and `1` for FreeType files. This build has **3 369**
names, 23 of them matching `dejavu`, because `g.mkfontcap` scanned
`/usr/lib/X11/fonts`, `/usr/share/X11/fonts`, `/usr/share/fonts` and `$GISBASE/fonts` and
wrote `DejaVuSans|DejaVu Sans|1|/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf|0|utf-8|`.
Note the name has no space, while the fontconfig family is `DejaVu Sans`. The full path of a font
file is accepted too, and that is what the shipped scripts pass: a path does not depend on the
fontcap of the machine, and a script can check that the file is there.

**The default font is `romans`, a stroke font, and a name that does not resolve is replaced
by it without a word.** Measured on one `d.text size=6` string in a 300×120 device (`size=` is
a percentage of the frame height, so the same call in a taller frame draws taller letters):

| `font=` | ink px | bbox |
|---|---|---|
| `DejaVuSans` | 223 | x 93-145, y 109-116 |
| `Helvetica` (absent here) | 298 | x 93-153, y 108-117 |
| `NotAFont` | 298 | identical to the row above |
| `romans` | 298 | identical |
| no `font=` at all | 298 | identical |

No error, no warning, rc 0 — a standard that prescribes a 6 pt grotesque quietly becomes a
stroke font with different metrics. `d.font font=NotAFont` is the only case that complains
(`Font name <NotAFont> is invalid. Check font name or consider running 'g.mkfontcap'`),
because `d.font` checks the name and the display modules do not. So: pass `font=` on every
text call, and check the output instead of the exit code.

```bash
d.fontlist | head                       # the 3 369 names (d.font -l is the same)
d.font -v | grep -i '^DejaVu'           # name|long name|type|path|index|encoding|
echo "$GISBASE/etc/fontcap"             # the file all of this comes from (root-owned here)
g.mkfontcap -s extradirs=/path/to/fonts # regenerate to stdout, adding a directory
export GRASS_FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf   # name OR a font file
```

`g.mkfontcap` without `-s` writes `$GISBASE/etc/fontcap`, so on a system install it needs
write access to `$GISBASE/etc` (here that file is root-owned). The non-root route is
`GRASS_FONT_CAP=$HOME/.grass-fontcap`, which `g.mkfontcap` writes and the drivers read —
`parse_fontcap()` falls back to `$GISBASE/etc/fontcap` with a warning if the file named by
`GRASS_FONT_CAP` cannot be opened. `GRASS_FONT` (a fontcap name **or** a full path to a
FreeType file, `lib/init/variables.html`) is read by the driver before the module draws, so
it is the way to give a whole script one face without touching every call;
`GRASS_ENCODING` sets the charset for strokable fonts.

An entry whose font file no longer exists is dropped while parsing
(`font_exists()` = `access(path, R_OK)`), so installing fonts later and not re-running
`g.mkfontcap` — or the reverse — shows up as a name that "should" exist. `d.text`,
`d.legend`, `d.barscale` and `d.northarrow` also take `path=` (a `.ttf` file) with
`charset=`; the parser does not check it: a nonexistent `path=` returns rc 0 with no
message, so look at the pixels. For what is installed system-wide:

```bash
fc-list | grep -i dejavu | head
```

And remember the two text systems size letters differently
(`d.vect label_size=` in device pixels, `d.text size=` in percent of frame height): a font
swap changes the ink of one without changing the other.

## Check it yourself

```bash
d.vect --help | sed -n '/label_layer/,/maxreg/p'   # the label options and their units
d.text --help                                      # -p/-g/-b/-r/-s and the 9 alignments
sed -n '151,240p' ~/dev/grass/display/d.vect/label.c  # where a label is placed, and why it is horizontal
```
