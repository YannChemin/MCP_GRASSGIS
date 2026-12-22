# Styling a class scheme in GRASS: the d.vect call list *is* the style

GRASS has no style objects: no `.sld`, no named style, no renderer template. What a
published cartographic style becomes here is an **ordered list of `d.vect` calls**, one
per drawing pass, each filtering the same map on a class column. Eleven such scripts are
shipped in `corpus/cartography/assets/render/` (1 740 `d.*` calls) and every one of them
runs on this build without an error; the numbers below were measured on GRASS 8.6.0dev in
`/usr/local/grass86`, mostly in a scratch `grass --tmp-project XY` session.

Reach the data with `grass_mapstyle(palette=…)` (one style), `grass_mapstyle(cls=…)` (one
class in every style) and `grass_mapstyle(standard=…)`; the machine table behind them is
`corpus/cartography/assets/colors/<style>_class.csv` with `cls, geom, group, ink_rgb,
fill_rgb, width_pt, dash, casing_rgb, casing_pt, glyph, symbol_line, opacity,
named_in_standard, provenance`.

## The shape of one pass

```bash
DPI=150                                        # paper units -> device pixels
px_pt() { awk -v v="$1" -v d="$DPI" 'BEGIN{w=v/72*d; printf "%d", (w<1&&w>0)?1:int(w+0.5)}'; }
px_cm() { awk -v v="$1" -v d="$DPI" 'BEGIN{w=v/2.54*d; printf "%d", (w<1&&w>0)?1:int(w+0.5)}'; }
L_hydro=1                                      # layer= is numeric, see below

d.vect map=spec layer=$L_hydro where="cls = 'hydro.area'" type=area \
       fill_color=179:217:255 color=179:217:255 width=$(px_pt 0.4) \
       legend_label="Surface d'eau"
```

* **Draw order is call order**, later calls on top. A published style therefore encodes
  itself as an ordering, not as a z field: casings, then lines, then labels.
* The class column is a plain text attribute (`cls`); `where=` is ordinary SQL without the
  keyword. One value per class, dotted group (`hydro.area`, `road.motorway`).
* `legend_label=` is what `d.vect` writes into the legend row for this pass
  (see `cartography/legends-layout`).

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

`440` of those legacy `boundary+centroid` calls were rewritten during ingest, and the
report's `type=area`-with-no-centroid cases are why the shipped scripts fill and stroke in
one call rather than two.

## Units: device pixels, not paper

The standards state width in points and symbol size in millimetres **at print scale**;
this `d.vect` takes **device pixels**.

| option | type on this build | unit |
|---|---|---|
| `width=` | integer, default 0 | pixels |
| `size=` (symbol) | float, default 5 | pixels (identical px at 600/1200/2400 px frames) |
| `label_size=` | integer, default 8 | pixels |
| `fontsize=` (`d.legend.vect`) | float, default 12 | pixels |
| `d.text size=` | 0-100, default 5 | **percent of frame height**, not px |

So `px = pt × DPI / 72` and `px = mm × DPI / 25.4`, computed at run time by `px_pt`/`px_cm`
above — that is how the shipped scripts keep the paper numbers readable and stay correct
when the frame changes. `DPI=150` is the default in every script.

Two clamps matter when the numbers get small:

* the cairo driver forces `width = MAX(MIN_WIDTH, width)` with `MIN_WIDTH 1`
  (`lib/cairodriver/line_width.c:17,30`), so the thinnest visible line is **1 px** — at
  150 dpi anything under ~0.5 pt is a 1 px line, and a style that separates classes by
  0.15 pt is not separable on screen;
* `width_scale=` only scales `width_column=`, it does *not* scale `width=`.
* `size=0` hides a glyph completely (1 ink pixel vs 33 measured) — that is how the ingest
  silenced 8 classes whose glyph this build cannot draw, without deleting the pass.

## `layer=` is a number

`d.vect --help` says "Layer number or name", but a name parses as 0 and dies inside the
category code: `ERROR: Option <layer> must be > 0`. Themed layer names therefore become
shell variables (`L_hydro=1`, `L_road=2`, …) — 1 729 calls ported this way. Default `1`;
`-1` means all layers. Keep one variable per theme even when they all equal 1: the
collision stays visible in the script, which is what a layer *name* was buying.

## What this build cannot express, and what to do instead

Verified: no `dash`/`dashpattern` option in any `d.*` module, no line offset, no fill
patterns, **no vector transparency anywhere** (`d.vect` has no alpha; the manual's only
"transparent" recipe is `fill_color=none`).

| style feature | GRASS workaround |
|---|---|
| dashed line | draw the class in its own ink; if the distinction is load-bearing, cut a dash into a symbol |
| casing / halo line | two passes on the same geometry: wide + light first, narrow + dark on top |
| hatched fill | keep the tint, name the engraving in the legend |
| 40 % opacity | lighten the ink toward paper yourself, or `fill_color=none` |

The ingest dropped 440 `alpha=` values and 1 342 `icon_area=0`/`icon_line=0` options for
exactly this reason, and each script's header lists every rewrite applied to it.

## Glyphs (`icon=`)

`icon=dir/name` is a **closed option**: `d.vect` validates it against the list
`icon_files()` (`display/d.vect/main.c:528`) builds by scanning `$GISBASE/etc/symbol`
**only**. A glyph in the mapset, or
on `GIS_DATA_PATH`, is rejected before anything is read —
`Value <mapstyle_x/glyph> out of range for parameter <icon>` — even though the reader
(`S_read()` in `lib/symbol/read.c`) would have found it via `G_find_file()`. (`ps.map`'s
`vpoints symbol=` has exactly that free resolution and draws these glyphs —
`cartography/psmap-print`.) The shipped
scripts therefore link their glyph directory into `$GISBASE/etc/symbol` in a small
preamble (11 links, one per style) and unlink their own links again at the end of the
script (`trap`, only links still pointing at its own `GLYPHS=`), so the install
accumulates nothing; that directory is user-writable
on this machine. The links are still **shared global state while a run lasts**: anything that
deletes them mid-sheet (an older script without the trap, a cleanup, a reinstall,
`g.extension`) silently drops every symbol from the run
still in progress — measured as a plate of 556 colours becoming one of 64 with no new error
message. Count the plate's colours, do not read the exit code.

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

## Reproducing a shipped plate

The scripts read one vector map (`$SPEC`, default name `specimen`) and nothing else. What it
needs in its table is printed in each script's header; in short, `cls` for every style and
`name` for the four that label features (`ca_nts50`, `fr_ign25`, `ppr_hazard`, `us_usgs_tm`):

```bash
grass --tmp-project XY --exec bash -c '
  export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=/tmp/plate.png \
         GRASS_RENDER_WIDTH=900 GRASS_RENDER_HEIGHT=900 GRASS_RENDER_FILE_READ=TRUE
  export SPEC=spec DPI=150
  v.mkgrid --overwrite map=spec grid=25,25 type=area
  v.db.addcolumn map=spec columns="cls varchar(60), name varchar(60)"
  v.db.update map=spec column=cls value="hydro.area"       where="cat%4=0"
  v.db.update map=spec column=cls value="area.forest"      where="cat%4=1"
  v.db.update map=spec column=cls value="boundary.commune" where="cat%4=2"
  v.db.update map=spec column=cls value="pub.beacon"       where="cat%4=3"
  v.db.update map=spec column=name value="spec feature"
  bash corpus/cartography/assets/render/render_ign_classique.sh'
```

That four-class smoke test is verified: rc 0, no stderr, `plate.png` 40 525 B, 674 678 ink px,
276 colours. Feeding it every code of the style (the loop in `scripts/check_render_runtime.sh`)
gives 46 426 B, 624 427 ink px, 556 colours.

* without `GRASS_RENDER_FILE_READ=TRUE` the run is **silent and wrong**: `render_ign_classique.sh`
  on the 625-area specimen gives 32 295 B / 18 810 ink px / 259 colours instead of
  46 426 B / 624 427 ink px / 556 colours, rc 0 and no stderr either way
  (`cartography/output-composition`);
* an **areas-only specimen leaves the `icon=` and label calls drawing nothing** — no error,
  just empty: a symbol needs point geometry, and the label calls in these sheets say
  `type=point` explicitly. Add a point specimen for that:
  `v.random n=500 out=spec_pt`, then `v.db.addtable` **before** `v.db.addcolumn` (`v.random`
  writes no attribute table, so an `addcolumn`+`UPDATE` alone leaves `cls` empty and the
  filters match nothing). `render_ign_classique.sh` on 500 such points: 93 442 B / 42 649 ink
  px / 1 466 colours — glyph anti-aliasing is what makes the count jump over the area plate's
  556. On areas, `render_ca_nts50.sh` measured 45 836 B / 530 colours **with and without** the
  `name` column filled: the labels were never reached;
* a missing `name` column is a **hard error** where the labels are reached, not a skip:
  `ERROR: Unable to open select cursor: 'select name from spec_pt where cat = 147'`, rc 1, once
  per labelled call, after the symbols were already drawn. With the column present the same
  sheet paints its lettering: 101 175 B / 46 439 ink px / 1 800 colours on points.

`scripts/check_render_runtime.sh` does all of this over the eleven sheets and prints the table
(`grass --tmp-project XY --exec bash scripts/check_render_runtime.sh`, ~15 min for all four
sections, `SECTIONS=contrast,areas` or `ONLY=render_ign_*` to run part of it). Set
`GRASS_RENDER_FILE` **per call** if you script it by hand (a named `layer=` or a session with no
monitor aborts early in `--tmp-project`), and never export `GRASS_LEGEND_FILE` (see
`cartography/legends-layout`).

## Check it yourself

```bash
d.vect --help | sed -n '/^Parameters:/,$p'          # the closed option list, incl. type=
grass --tmp-project XY --exec d.vect map=m type=boundary+centroid   # the legacy form dies
sed -n '304,440p' ~/dev/grass/lib/symbol/read.c     # the symbol grammar and its errors
sed -n '17,31p'   ~/dev/grass/lib/cairodriver/line_width.c          # MIN_WIDTH
grep -rn "icon_files" ~/dev/grass/display/d.vect/main.c             # where icon= is validated
```
