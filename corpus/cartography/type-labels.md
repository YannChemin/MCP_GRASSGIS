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
| `font=` | name | - | a fontconfig name; the shipped scripts use `DejaVuSans` |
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
are different renderings of the *same* standard. The shipped render scripts carry
`label_size=$(px_pt 6.0)` and `DPI=150` at the top for exactly that reason
(1 611 paper-unit values ported across all 11 scripts). A 0.4 pt label at print scale
rounds to 1 px on screen and stops being the distinction the standard intended: below
about 5 pt at 150 dpi, the sizes in a scheme are no longer separable.

## Getting labels on top, and out of the legend

`d.vect` draws geometry and text in the same call, so the last call wins. The shipped
scripts keep a dedicated label theme (`layer=$L_label`, `cls = 'label'`) drawn last:

```bash
d.vect map=spec layer=$L_road  type=line color=26:26:26 width=$(px_pt 1.1)   # geometry
d.vect map=spec layer=$L_label size=0 attribute_column=name \
       label_size=$(px_pt 6.0) -s                                            # text, -s: not in the legend
```

`-s` matters: without it the text pass appends its own row to the legend file. Label
features need their own point geometry — a label attached to a line has nothing to sit on
in GRASS, which is why the compiled schemes carry `cls = 'label'` points instead of naming
the line features.

## Type that varies by attribute

A standard that sizes city names by population, or sets water bodies in blue italic, costs
**extra calls, not extra options**: this `d.vect` has `size_column=` for symbols and
`width_column=` for lines, but **no column-driven label size**, and no italic or slant
option (an italic look means naming a font whose face is italic). So a three-tier
settlement hierarchy is three passes, and the tiers have to be real SQL bands:

```bash
while read -r band size; do
  d.vect map=spec layer=$L_place type=point where="$band" size=0 \
         attribute_column=name label_size=$size label_color=26:26:26 xref=center -s
done <<'BANDS'
cat >= 200000    10
cat >= 50000     8
1 = 1            6
BANDS
```

Same for colour-coded lettering (blue water names, green wood names, brown relief names):
one call per class, in the standard's order, each with its own `label_color=`. `-s` keeps
those text-only passes out of the legend. The report's compiled schemes do exactly this -
their label theme is `cls = 'label'` points carrying the size and ink the standard names.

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

## Fonts

`font=` wants the name fontconfig knows, not a file name (`font=DejaVuSans` works on this
machine; `font=DejaVu Sans` with a space is quoting-sensitive in a shell script, which is
why every shipped call uses the unspaced name). `path=` on `d.text`, `d.legend` and
`d.barscale` takes an actual `.ttf` when the name does not resolve. To see what is there:

```bash
fc-list | grep -i dejavu | head
```

## Check it yourself

```bash
d.vect --help | sed -n '/label_layer/,/maxreg/p'   # the label options and their units
d.text --help                                      # -p/-g/-b/-r/-s and the 9 alignments
sed -n '151,240p' ~/dev/grass/display/d.vect/label.c  # where a label is placed, and why it is horizontal
```
