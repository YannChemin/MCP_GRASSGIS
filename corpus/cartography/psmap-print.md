<!-- corpus/cartography/psmap-print.md -->
# Print sheets with `ps.map`: fill patterns, casings, dashes and true scale

The `d.*` + cairo path is a preview (see `cartography/output-composition`): what it
cannot do at all — area fill patterns, per-layer line styles, line offsets, vector text
at true paper size without bitmap sampling — `ps.map` does, because it writes its own
PostScript instead of rasterising into a cairo surface. One plain-text instruction file
in, one PostScript or EPS file out, at a true `scale 1:25000` on a named paper. The
wxGUI print composer `g.gui.psmap` (`gui/wxpython/psmap/`) writes this same instruction
format, so a headless sheet can be opened and adjusted there by hand (the GUI itself is
`TODO verify` here — this build is headless).

Everything below was checked against GRASS 8.6.0dev in `/usr/local/grass86`, its source
in `~/dev/grass`, and a scratch `grass --tmp-project XY` run whose exact calls and
numbers are at the end.

## Shape of the instruction file

`ps.map [-rpeb] input=file output=file [copies=1-20]` (`ps.map --help`): `-r` rotates the
page 90°, `-p` lists the named paper formats, `-e` writes **EPS** instead of PS, `-b`
prints the map box position in inches and exits.

The instruction file is a sequence of top-level keywords. Any keyword that styles
something opens a **block** that consumes further lines until a lone `end`; the whole
file likewise ends with a top-level `end` (`input.c:36-39` — a bare `end` returns, `exit`
quits; the block readers, e.g. `r_paper.c:21-75`, `r_border.c`, `r_vareas.c`, all run on
`input(2, …)`). Two traps in that grammar:

* A block-only keyword with **no** `end` swallows the rest of the file and dies deep in
  its own reader — `paper` eaten by `read_paper()` reports the next drawing instruction
  as `illegal paper sub-request`, `border y` as `illegal border sub-request`
  (`r_paper.c:73`, `r_border.c:68`).
* Data after the final `end` only **warns** (`Data exist after final 'end' instruction!`,
  `r_instructions.c:52-58`) — the missing-trailing-newline class of trap `d.out.file`
  shares (output-composition).

```sh
paper a4
end
maploc 2 2 8 8          # x y [width height], inches from the paper's top-left
border y
  color black
  width 1
end
vareas grid
  layer 1
  fcolor grey
  pat $GISBASE/etc/paint/patterns/diag_down.eps
  pwidth 0.5
  label Hatch patch
  lpos 1
end
end                     # end of the instruction file
```

## Page geometry

| instruction | takes | source / measured |
|---|---|---|
| `paper <name>` | a named format (`ps.map -p` lists them), then optional `width/height/left/right/top/bottom` overrides in inches, `end` | `r_instructions.c:88-97`, `r_paper.c:21-75` |
| `maploc x y [w h]` | 2 or 4 doubles; map box in inches | `r_instructions.c:101-115` |
| `border y\|n` | then `color`, `width`, `end` | `r_instructions.c:186-191`, `r_border.c:50-68` |
| `scale` | `1:#` \| `# inches` \| `# panels` \| `1 inch = #` (miles) — the help string in `r_instructions.c:30` is authoritative | with no `scale`, ps.map picks one: measured `Scale set to 1 : 683` for `maploc 2 2 8 8` over a 100×100 scratch region |
| `scalebar` | **refused in lon/lat**: `scalebar is not appropriate for this projection` | `r_instructions.c:191-196` |
| `header`, `mapinfo`, `colortable`, `outline`, `rectangle`, `region`/`window`, `copies`, `text`, `comments` | the rest of the furniture | `r_instructions.c` help table |

Scale is the one thing `d.*` cannot express at all: `ps.map` sizes the map box to the
paper, so `scale 1:25000` means the printed scale, not a zoom factor.

## `vareas`: the fill patterns `d.vect` has none of

Sub-keys (all in the block until `end`): `layer`, `cats`, `where`, `masked`, `width`,
`color`, `rgbcolumn`, `fcolor`, `label`, `lpos`, `pat`/`pattern`, `pwidth`, `scale`
(`r_vareas.c:87-197`).

`pat`/`pattern` takes an EPS file. A path starting `$GISBASE` is expanded at parse time
(`r_vareas.c:172-183`) — that is the portable way to reference the **22 EPS hatches
shipped in `$GISBASE/etc/paint/patterns`** (`ls` on this build: `brick`, `cross_diag*`,
`cross_normal*`, `diag_down*`, `diag_up*`, `horiz_line*`, `horiz_zigzag`, `polka_dot`,
`railroad_*`, `vert_line*`, `vert_zigzag`). `pwidth`/`scale` tune the tile. Measured:
`diag_down.eps` at `pwidth 0.5` paints through `ps.map` with rc 0 in the smoke sheet
below — this is the marsh/sand/hatch vocabulary the 149-class scheme keeps asking for
and the cairo sheets can only tint.

## `vlines`: casings, dashes, offsets per lane

Sub-keys: `layer`, `cats`, `where`, `masked`, `type`, `style`, `linecap`, `width`,
`cwidth`, `offset`, `coffset`, `hwidth`, `color`, `rgbcolumn`, `hcolor`, `label`, `lpos`,
`ref`, `scale` (`r_vlines.c:95-315`; semantics from `ps.map.md`):

| key | what it does |
|---|---|
| `hcolor` + `hwidth` | highlight (casing) around the line, width in **points** |
| `cwidth` | line width = `cwidth × category value`; `width` then only feeds the legend |
| `offset` / `coffset` | parallel lanes at `offset` points (1/72 in, ±decimals) / `coffset × category`; the manual calls **both experimental** |
| `style` | `solid`, `dashed`, `dotted`, `dashdotted`, or a `0`/`1` draw-mask string (`00001111`…) |
| `linecap` | `butt` (default), `round`, `extended_butt` — dash ends included |

This is the only dash support in GRASS vector output: `d.vect` has no dash option at all
(`cartography/grass-styling`), and the cairo drivers round every line to whole device
pixels. Measured: `hcolor red hwidth 1 offset 0.5` parses and draws with rc 0.

## `vpoints`: symbols with no closed list

Sub-keys: `layer`, `cats`, `where`, `masked`, `type`, `width`, `color`, `fcolor`,
`rgbcolumn`, `label`, `lpos`, `symbol`, `eps`, `size`, `sizecol`/`sizecolumn`, `scale`,
`rotate`, `rotatecolumn` (`r_vpoints.c:88-260`).

* `symbol` is stored **unchecked** at parse time — the parser's own comment says
  `TODO: test here if isymbol exists` (`r_vpoints.c:186-190`). At draw time it is
  resolved through `S_read()` → `G_find_file()`, with a fallback warning
  (`Cannot read symbol, using default icon`, `ps_vpoints.c:79-88`). So unlike `d.vect`'s
  `icon=`, which refuses anything outside its `$GISBASE/etc/symbol` scan
  (`cartography/grass-styling`, TODO §6), `ps.map` follows `G_find_file()`'s search path.
  Measured: `symbol mapstyle_ign_classique/aerodrome` — one of the ingested glyphs —
  draws in the smoke sheet with rc 0. Whether a symbol in a *mapset's* `symbol/` element
  also resolves is `TODO verify` here.
* `size` is a **multiplier of the symbol's designed size**, not points or pixels: the
  manual says "number of times larger than the size it is in the icon file", and the code
  feeds it straight to `symbol_save()` (`ps_vpoints.c:142-179`). Exact conversion to paper
  mm for a given glyph is `TODO verify`. (`d.vect size=` is device pixels; the
  shipped scripts convert points with `ms_px`.)
* `eps <file>` inlines an EPS per point; a `$` in the path is replaced by the **category
  number** per symbol (`r_vpoints.c:192-218`) — per-feature artwork, which no `d.*` call
  can do.
* `sizecolumn` + `scale` size symbols from an attribute; `rotatecolumn` rotates; both
  scaled/validated per feature with warnings (`ps_vpoints.c:142-179`).

## `vlegend` and layer legend rows

`vlegend` block keys: `where`, `fontsize`, `font`, `width`, `cols`, `border`, `span`
(`r_vlegend.c:44-89`) — there is **no** `pos`; the legend is assembled from each
`vareas`/`vlines`/`vpoints` block's `label` + `lpos`. Same contract as
`d.legend.vect`, with two conveniences on top (`ps.map.md`): `lpos 0` omits a layer from
the legend, and **several layers sharing one `lpos` merge into one row** labelled from
the first.

## Output

Measured on the smoke sheet: `ps.map` writes its own PostScript, and — unlike the `d.*`
ps driver (TODO §6 "the ps driver emits no `setpagedevice`") — it **does** write
`setpagedevice` (1 × in a 26 565-byte sheet), so `ps2pdf` and friends get real page
geometry. `ps.map -e` gives EPS; `ps.map -p` prints the paper table.

The `ps2pdf` step is Ghostscript, and its failures still leave a plausible file: a run
over a **missing** input exits 1 yet writes a 2 580-byte, one-page, well-formed PDF.
Check the page (`pdfinfo`, byte count), not the file's magic number.

## Measured: the smoke sheet

One scratch `grass --tmp-project XY` session (`grass --tmp-project XY --exec bash
scripts/psmap_smoke.sh` from the MCP_GRASSGIS checkout): `v.mkgrid` 5×5 areas,
`r.contour` lines, `v.random` 20 points; instruction file exactly as the blocks above,
`pattern` `$GISBASE/…/diag_down.eps pwidth 0.5`,
`vlines … hcolor red hwidth 1 offset 0.5`, `vpoints … symbol
mapstyle_ign_classique/aerodrome size 8`, `vlegend fontsize 10`, then `ps2pdf`:

| step | result |
|---|---|
| `ps.map input=sheet.psmap output=sheet.ps` | rc 0, 26 565 B PS, `ps.map complete. PostScript file … successfully written.` |
| `grep -c setpagedevice sheet.ps` | 1 |
| `ps2pdf sheet.ps sheet.pdf` | rc 0, 8 867 B PDF |
| `ps2pdf` over a missing input | rc 1 but a 2 580-byte one-page PDF on disk |

The same session also proves the alpha recipe in `cartography/output-composition`
(`g.pnmcomp` over per-class PPM + PGM pairs).

## Where this sits in the two-tier output

Tier 1, the fast map: the shipped `assets/render/*.sh` scripts, a cairo raster in half a minute,
with dashes, hatches and patterns drawn from maps cut at paper size. Tier 2, the print sheet: `ps.map` instruction file per style, `ps.map input=sheet_<pal>.psmap
output=sheet_<pal>.ps`, `ps2pdf`, true scale, patterns and casings. The class matrix
(`assets/registry/class_matrix.csv`) already carries the values a `.psmap` needs per
class: fill/ink RGB, `width_pt`, `dash` → `style`, `casing_rgb`/`casing_pt` → `hcolor`/`hwidth`,
glyph → `symbol`, `opacity` → per-class `g.pnmcomp` layer (the map-styles report has a
generator, `scripts/make_psmap.py`; its sheets are not part of this corpus).

`TODO verify` on this page: `g.gui.psmap` round-trip on a headless build; mapset-level
`symbols/` lookup in `S_read()`; paper-unit conversion of `vpoints size`.
