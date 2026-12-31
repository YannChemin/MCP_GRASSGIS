# Styling a class scheme in GRASS: the d.vect call list *is* the style

GRASS has no style objects: no `.sld`, no named style, no renderer template. What a
published cartographic style becomes here is an **ordered list of drawing calls**, one per
class and per pass. One script per compiled style is shipped in
`corpus/cartography/assets/render/`, and `scripts/check_render_runtime.sh` runs them all and
reads the colour of every class back from the sheet. The numbers below were measured on GRASS
8.6.0dev in `/usr/local/grass86`, mostly in a scratch `grass --tmp-project XY` session.

Reach the data with `grass_mapstyle(palette=…)` (one style), `grass_mapstyle(cls=…)` (one
class in every style) and `grass_mapstyle(standard=…)`; the machine table behind them is
`corpus/cartography/assets/colors/<style>_class.csv` with `cls, geom, group, ink_rgb,
fill_rgb, width_pt, dash, casing_rgb, casing_pt, glyph, symbol_line, opacity,
named_in_standard, provenance`.

## How a shipped script is built

A script defines four helpers and then calls them, one line per class and pass, bottom to top:

```bash
ms_area  hydro_area 170:213:233 1            # map  colour  opacity
ms_line  hydro_area 63:134:190 0.4 1         # map  colour  width in pt  opacity
ms_point pub_church church 10 20:20:20 1     # map  sign  size in pt  colour  opacity
ms_label hydro /path/font.otf 7 63:134:190 255:254:249   # kind  font  size in pt  colour  halo
```

* **Draw order is call order**, later calls on top. A published style therefore encodes
  itself as an ordering, not as a z field: fills, casings, lines, signs, then names.
* **One vector map per class**, named `<SPEC>_<class with its dots as underscores>`:
  `road.motorway` is `spec_road_motorway`. There is no `where=` and no class column.
* **A map that does not exist is skipped without a message** (`ms_have`), so a script runs on
  whatever part of the scheme you have. The reverse holds too: a misspelt map name is silent.
* **Names after a double underscore are derived maps**, cut at paper size before drawing:
  `__d` dashes, `__h` hatches, `__p` area patterns, `__m` marks along a line, `__f` line
  fills. They come from the report's `scripts/derive_engraving.py`. A class that is only
  dashed, such as `road.track` in most styles, **draws nothing until its `__d` map exists**.
* Sizes stay in points in the calls; `ms_px` turns them into pixels from `MS_DPI`.

To draw one class from a single map with a class column instead, filter it yourself:

```bash
DPI=150
px_pt() { awk -v v="$1" -v d="$DPI" 'BEGIN{w=v/72*d; printf "%d", (w<1&&w>0)?1:int(w+0.5)}'; }
d.vect map=topo layer=1 where="cls = 'hydro.area'" type=area \
       fill_color=179:217:255 color=179:217:255 width=$(px_pt 0.4) \
       legend_label="Surface d'eau"
```

`where=` is ordinary SQL without the keyword, and `legend_label=` is what `d.vect` writes
into the legend row of this pass (see `cartography/legends-layout`).

## `type=` — what each value actually draws

Verified values on this build: `point, line, boundary, centroid, area, face`
(`d.vect --help`), and the effect of each with the two colour options:

| call | result |
|---|---|
| `type=area fill_color=X color=Y` | fills with `X`, strokes the boundary with `Y` |
| `type=area fill_color=X color=none` | fills, leaves the boundary unstroked |
| `type=boundary,centroid color=Y icon=…` | strokes boundaries, draws centroid symbols, **no fill** |
| `type=boundary+centroid` | **rejected**: `ERROR: Value <boundary+centroid> out of range for parameter <type>` — legacy syntax; here it means `type=area` |
| `type=auto` | **rejected**: `ERROR: Value <auto> out of range for parameter <type>`, `Legal range: point,line,boundary,centroid,area,face`, rc 1 — there is no "auto" here, even though omitting `type=` really does default to something (`point,line,area,face`, read out of the interface: **no `centroid`, no `boundary`**) |
| `icon=… size=24` with no `type=`, on a map of areas | draws the areas and **no symbol** (measured on a 10×10 grid: 360 000 ink px, 6 colours). Symbols live on points; to put one on an area, ask for `type=centroid` (same call: 17 700 ink px, 53 colours). `type=point` on that map draws nothing at all: 0 ink px, rc 0, no message |

The shipped scripts give a filled and outlined class two calls, `type=area` with `color=none`
and then `type=line,boundary`, so that the outline can lie above its neighbours' fills.

## Units: device pixels, not paper

The standards state width in points and symbol size in millimetres **at print scale**;
this `d.vect` takes **device pixels**.

| option | type on this build | unit |
|---|---|---|
| `width=` | integer, default 0 | pixels |
| `size=` (symbol) | float, default 5 | pixels (identical px at 600/1200/2400 px frames) |
| `label_size=` | integer, default 8 | pixels |
| `fontsize=` (`d.legend.vect`) | float, default 12 | pixels |
| `d.text size=` | 0-100, default 5 | **percent of the map rectangle height** (the region fitted to the frame; equal to the frame height only when their aspects match — `cartography/type-labels`), not px |

So `px = pt × DPI / 72` and `px = mm × DPI / 25.4`, computed at run time: the shipped scripts
keep the paper numbers readable and stay correct when the resolution changes. They read it
from `MS_DPI`, 300 by default.

Two clamps matter when the numbers get small:

* the cairo driver forces `width = MAX(MIN_WIDTH, width)` with `MIN_WIDTH 1`
  (`lib/cairodriver/line_width.c:17,30`), so the thinnest visible line is **1 px** — at
  150 dpi anything under ~0.5 pt is a 1 px line, and a style that separates classes by
  0.15 pt is not separable on screen;
* `width_scale=` only scales `width_column=`, it does *not* scale `width=`.
* `size=0` hides a glyph completely (1 ink pixel vs 33 measured).

## `layer=` is a number

`d.vect --help` says "Layer number or name", but a name parses as 0 and dies inside the
category code: `ERROR: Option <layer> must be > 0`. Default `1`; `-1` means all layers. The
shipped scripts avoid the question with one map per class. If you keep several themes in the
layers of one map, give each number a shell variable (`L_hydro=1`, `L_road=2`).

## What this build cannot express, and what to do instead

Verified: no `dash`/`dashpattern` option in any `d.*` module, no line offset, no fill
patterns, **no vector transparency anywhere** (`d.vect` has no alpha; the manual's only
"transparent" recipe is `fill_color=none`).

| style feature | GRASS workaround |
|---|---|
| dashed line | cut the line into dashes at paper size and draw those (the `__d` maps) |
| casing / halo line | two passes on the same geometry: wide + light first, narrow + dark on top |
| hatched or patterned fill | draw the tint, then the hatch or the signs as geometry (the `__h` and `__p` maps) |
| 40 % opacity | draw the class into an image of its own and blend with `g.pnmcomp`, as the scripts do |
| label halo | shifted copies of the label under it: see `cartography/type-labels` |

With `MS_OUT=sheet.png` a script opens a new image each time the opacity changes and `ms_end`
blends the stack over the paper colour (`cartography/output-composition`). Without `MS_OUT`
the calls draw straight into the current monitor or `GRASS_RENDER_FILE`, all opaque.

## Glyphs (`icon=`)

`icon=dir/name` is a **closed option**: `d.vect` validates it against the list
`icon_files()` (`display/d.vect/main.c:528`) builds by scanning `$GRASS_ETCDIR/symbol`
**only**, which is `$GISBASE/etc/symbol` unless you set the variable. A glyph in the mapset, or
on `GIS_DATA_PATH`, is rejected before anything is read —
`Value <mapstyle_x/glyph> out of range for parameter <icon>` — even though the reader
(`S_read()` in `lib/symbol/read.c`) would have found it via `G_find_file()`. (`ps.map`'s
`vpoints symbol=` has exactly that free resolution and draws these glyphs —
`cartography/psmap-print`.) The shipped
scripts therefore need `GRASS_ETCDIR` to point at a folder that holds the signs, and
`scripts/symbol_overlay.sh` makes one: links to everything in the installed `etc`, plus the
`mapstyle_*` signs. Set the variable **inside** the session (GRASS sets its own at start-up),
and do not unset it there: `d.vect` then stops with `Variable 'GRASS_ETCDIR' not set`. Earlier
versions linked the signs into the installed GRASS for the length of a run, and lost them
whenever another job tidied that folder.

The grammar the reader accepts (`lib/symbol/read.c`, all verified by running it):

```
VERSION 1.0            # must be exactly 1.0
BOX x y x2 y2          # sets the scale: xscale = 1/(x2-x), yscale = 1/(y2-y)
STRING | POLYGON       # start a part
  COLOR r g b | COLOR NONE
  FCOLOR r g b | FCOLOR NONE
  RING                 # a ring holds ELEMENTS, not coordinates
    LINE               # the only element that takes a coordinate list
      x y
      x y
    END
    ARC x y r a1 a2 [clock]
  END
END
```

Three shapes the report's compiler emitted and this reader refuses — all fixed in the
shipped tree by `grassify_symbol()`:

1. `COLOR 26:26:26` — the colour is parsed with `sscanf(data, "%d %d %d")`, so a colon list
   warns `Incorrect symbol color: 'COLOR 26:26:26', using default.` and the part silently
   takes the default ink. Space-separated only.
2. A bare coordinate list inside `RING` — `RING` reads elements, so `0.180 0.050` is an
   unknown keyword: `Unknown keyword in symbol: '0.180 0.050'` aborts the **whole file**,
   `d.vect` then says `Unable to read symbol <…>, unable to display points` and the class
   has no sign at all.
3. `COLOR`/`FCOLOR` written outside any `STRING`/`POLYGON` — the reader stores it into the
   current part, which is still null there, and `d.vect` dies with
   `munmap_chunk(): invalid pointer`. The report wrote the part colour both at top level
   and inside each part, so dropping the loose one loses nothing.

`icon_area=`/`icon_line=` are *not* "area/line glyphs": they are the **legend** symbols for
the row `d.vect` appends, and `0` aborts the call.

## Drawing your own data with a shipped script

Tested as written, from a checkout of this repository. `topo` stands for a map with a class
column `cls`; the signs and names are points:

```bash
export ETCO=$(bash scripts/symbol_overlay.sh)
grass --tmp-project XY --exec bash -c '
  g.region -s n=100 s=0 e=100 w=0 res=1
  v.mkgrid map=topo grid=5,5 type=area
  v.db.addcolumn map=topo columns="cls varchar(60)"
  v.db.update map=topo column=cls value=hydro.area where="cat % 2 = 0"
  v.db.update map=topo column=cls value=cover.wood.mixed where="cat % 2 = 1"
  for c in $(v.db.select -c map=topo columns=cls group=cls); do     # one map per class
    v.extract input=topo where="cls = '"'"'$c'"'"'" output=spec_${c//./_}
  done
  v.random output=spec_pub_church npoints=12 seed=1
  echo "20|50|Vienne|VIENNE" | v.in.ascii input=- output=spec_label_city format=point \
    columns="x double precision, y double precision, name varchar(40), caps varchar(40)"
  export GRASS_ETCDIR=$ETCO GRASS_RENDER_WIDTH=900 GRASS_RENDER_HEIGHT=900
  export SPEC=spec MS_DPI=150 MS_OUT=/tmp/sheet.png
  bash corpus/cartography/assets/render/render_ign_classique.sh'
```

* `GRASS_RENDER_WIDTH` and `GRASS_RENDER_HEIGHT` are required with `MS_OUT` and for names:
  without them the script stops at the first label or at the blend with `unbound variable`.
  Give the frame the proportions of the region.
* A label map is `<SPEC>_label_<kind>`, points with a column `name`; the kinds a style sets in
  capitals read a column `caps` instead, because neither `v.label` nor `d.vect` changes case.
* Each `ms_label` line names a **font file**. One that is not on the machine is reported,
  `ERROR: no font file …`, and that kind of name is left out.
* `v.random` and `v.mkgrid` maps need no table: only the label maps are read for attributes.
* Never export `GRASS_LEGEND_FILE` (see `cartography/legends-layout`).
* **Quote SQL values with single quotes, even inside `bash -c '...'`.** In SQLite a
  double-quoted word is an identifier first and a string only if no column has that name.
  Measured with SQLite 3.46.1 on a map with a `label` column holding `tree`, `label`, `grass`:
  `where="label = 'tree'"` and `where="label = \"tree\""` both select one row, but
  `where="label = \"label\""` selects **all three** (the column compared with itself), and
  `where="label = 'label'"` the one row. A class named like a column silently takes every
  feature. Inside a single-quoted `bash -c` block write `'"'"'tree'"'"'`, as above.

`scripts/check_render_runtime.sh` does this for every style. It gives each of the 451 maps
the scripts name a cell of its own, draws every sheet, and compares the colour in each cell
with the call that drew it: 7 740 cells over 38 styles, all as called. A missing sign,
font or map leaves an empty cell and is named; an exit code would not show it. The full run
takes about 8 minutes on this machine; `ONLY="render_ign_*"` and `SECTIONS=sheets,legends`
limit it.

## Check it yourself

```bash
d.vect --help | sed -n '/^Parameters:/,$p'          # the closed option list, incl. type=
grass --tmp-project XY --exec d.vect map=m type=boundary+centroid   # the legacy form dies
sed -n '304,440p' ~/dev/grass/lib/symbol/read.c     # the symbol grammar and its errors
sed -n '17,31p'   ~/dev/grass/lib/cairodriver/line_width.c          # MIN_WIDTH
grep -rn "icon_files" ~/dev/grass/display/d.vect/main.c             # where icon= is validated
```
