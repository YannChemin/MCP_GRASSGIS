# TODO

Tracking for this repository. `[x]` means done **and verified on this machine**;
`[ ]` is open. Sections are roughly the order they are worth doing in.
Last pass: 21 December 2026.

Verify a claim against this build before ticking a box: `--help` or the source
in `~/dev/grass`, or a real run in a scratch session
(`grass --tmp-project XY --exec ...`). Unverifiable statements end with
`TODO verify` instead of being asserted.

## 1. Serve the map-making knowledge

Done: the standards' numbers are reachable from the tools, and the shipped
assets run on this GRASS.

- [x] `scripts/build_cartography.py` emits valid `r.colors` rules: point form
  `value r:g:b`, each hypsometric band pinned at both ends (36 bands). Checked
  further than the original note: a rule line is *one value plus one colour*
  (`lib/raster/color_rules.c:64-70`), so the three-number "range" form is not a
  range at all - `0 1499 234:220:193` is refused only because 1499 is not a
  colour component, while `0 100 255:0:0` is **accepted and paints 100:255:0**.
  Pinning is also measured, not assumed: 21 greys across an unpinned ramp, 2
  when both ends are pinned.
- [x] Every shipped `.rules` file is applied to a scratch raster at build time:
  18 of 18 pass (`rules_ok`, `rules_failed: {}`), and the verdict is printed on
  `palettes.md` and in `grass_mapstyle` cards.
- [x] `cartography` is in `config.SECTIONS`, in `api.topics()`, in
  `registry.FILES`/`registry.cartography()` and in `corpus/INDEX.md`;
  `grass_topics`/`grass_topic`/`grass_search` reach the 9 pages there.
- [x] `grass_mapstyle` tool (+ `api.mapstyle` + `grassgis mapstyle` CLI):
  palette/standard code → ink model, coverage, contrast, provenance and the
  asset paths with their check verdicts; class code → ink/fill/width/casing/
  glyph in every palette that styles it, plus the calls that draw it; free text
  over all three. 10 tools, 2 prompts now.
- [x] `grassgis build cartography` exists and `build all` runs it, honouring
  `$GRASSGIS_MAP_STYLES` and returning 0 without touching the corpus when the
  report folder is absent.
- [x] `tests/grassgis_test.py` covers it (`test_cartography_is_served`: registry
  sizes, palette card, class card, the four pages resolving by bare name, no
  unknown render options), `INSTRUCTIONS` has the step, README lists the tool.
- [x] The shipped render scripts **run**: 11/11 in a scratch session, 1 740
  `d.*` calls, zero errors, after the ingest ports them onto this build (legacy
  names, `type=boundary+centroid`→`type=area`, paper units in
  `px_pt()`/`px_cm()` with `DPI`, numeric `layer=$L_<name>`, `alpha=` and
  `icon_area=0`/`icon_line=0` dropped, glyph dirs linked into
  `$GISBASE/etc/symbol`, 948 glyph files rewritten onto the grammar
  `lib/symbol/read.c` parses, one 9-field `.legend` per style). Every script's
  header counts the rewrites applied to it.

- [x] 31 December 2026: the scripts of the 34 styles have a new form (one map per class, helper
  calls). Legends, checks, `check_render_runtime.sh` and the practice pages follow it; the
  figures of 21 December in this file are those of the first eleven scripts.

## 2. GRASS styling practice pages

Written and measured: `corpus/cartography/{grass-styling,colour-tables,
type-labels,legends-layout,output-composition}.md` plus the `cartography/README.md`
index. The facts that were guesses are now either measured or gone:

- [x] `grass-styling.md` - the `d.vect` call list as the style; `type=` table
  including `type=area` filling *and* outlining, and
  `type=boundary+centroid` being refused; device pixels vs paper (`MIN_WIDTH 1`
  in the cairo driver is the floor under every thin line); numeric `layer=`;
  no dashes/offsets/fill patterns/alpha and the workaround for each; the symbol
  grammar and its three rejection modes (colon colour, coordinates loose in a
  `RING`, `COLOR` outside a part → `munmap_chunk(): invalid pointer`).
- [x] `colour-tables.md` - the grammar above, `nv`/`default` accepted and `x`
  refused, percent point rules, comments and blank lines allowed, pinned bands
  vs interpolation (measured), `r.colors -l/-d/-n/-g/-a/-e` and why the last
  three break a standard's bands, `r.colors.out` (no `-e`; `format=json`,
  `color_format=rgb|hex|hsv|triplet`), contrast metrics with the formula, and
  the class-table-vs-ramp choice.
- [x] `type-labels.md` - `d.vect` label options with this build's types
  (`label_size` integer px, `label_size=0` hides text), labels without geometry,
  the halo that *does* exist (`label_bcolor=`, 329 outline px measured - which
  corrects the report's comment, now rewritten by the ingest), labels from the
  middle vertex of a line (`show_label_line`), no `label_size_column` so
  size-by-attribute means one call per band, `d.text` percentages and its
  `-p/-g/-b/-r/-s`, and where `font=` comes from.
- [x] `legends-layout.md` - the 9-field legend file field by field, the three
  ways to segfault `d.legend.vect` (comment / blank line / short row: `draw.c`
  indexes `tokens[7]` with no count check), subtitle rows and the
  `sizeof(GNAME_MAX)` slip that makes the needle `|||`, why `GRASS_LEGEND_FILE`
  must not be exported (`d.vect` appends one row per run: 40 calls → 40 rows),
  the module's own layout arithmetic, `d.legend` for banded rasters, every
  flag of `d.legend`/`d.barscale`/`d.northarrow`/`d.erase`, and where `at=`
  really lands, measured on a 400×400 frame (including which values push a
  barscale or legend box off the plate).
- [x] `corpus/INDEX.md`, the README generator table and `AGENTS.md` now say
  which `corpus/cartography/` files are hand-written and which are generated,
  and `build_cartography.py` was corrected where it asserted something false
  about this build (`glyphs.md`: `icon=` resolves in `$GISBASE/etc/symbol` only,
  symbol `size=` is device pixels).

- [x] Fifth page `corpus/cartography/output-composition.md`, every claim run on this
  build: immediate mode vs a monitor (`GRASS_RENDER_IMMEDIATE` beats `MONITOR`,
  `r_raster.c:86-131`; without either, every `d.*` dies), the full `GRASS_RENDER_*`
  list read out of the source, the cairo extension-to-surface table (`.pdf`/`.ps`
  `.svg` are vector; page size in points = `GRASS_RENDER_WIDTH`/`_HEIGHT`, measured
  `1190x842 pts (A3)`), what stays vector (144 SVG `<path>`s, PS `lineto`) vs what
  does not (an 11-glyph label = 11 bitmaps + 11 soft masks, 33 with `-b`;
  `pdftotext` empty), and **the stacking rule**: both raster drivers need
  `GRASS_RENDER_FILE_READ` exactly `TRUE` to read the previous content back
  (`graph.c:180-181`, `graph_set.c:118-119`) while a vector surface forces it off
  (`graph.c:184-187`) - measured with `render_ign_classique.sh` on a 147-class
  specimen (18 810 ink px without it, 624 427 with it, 24 410 ink px of paper straight to
  `.pdf` =
  the last `d.legend.vect` only, all with rc 0); why `d.mon` works anyway (its `env`
  file carries `FILE_READ=TRUE`, `start.c:188-242`, loaded over the caller's env by
  `render_cmd.py:read_env_file()`); `d.out.file` writing nothing in 3 headless
  variants (its source only queues the command, no trailing newline; `format=` has no
  PDF); `d.frame` storing geometry that **nothing applies headless** while
  `GRASS_RENDER_FRAME=t,b,l,r` does place panels in both modes (measured clipping,
  letterboxing and a two-panel plate); `d.grid` values and flags, `d.colortable`
  filling the canvas unless put in a frame, `r.relief`+`d.shade brighten=` (mean
  luminance 31.9/38.0/47.3), `r.blend` and `-c` broken by the local `r.composite`
  addon (three maps instead of one), and the ps-driver path
  through ghostscript (whose page comes from `GRASS_RENDER_PS_PAPER`, not the pixels).
- [x] Font plumbing, in `type-labels.md`: `font=` is a **fontcap name**
  (`$GISBASE/etc/fontcap` or `$GRASS_FONT_CAP`, 3 369 entries here, format
  `name|long|type|path|index|encoding`, entries with a missing file dropped at
  parse by `font_exists`), the default font is the `romans` stroke font, and an
  unresolvable `font=` **silently** draws in `romans` (measured: identical ink and
  bbox to `font=romans`, rc 0, no message) - only `d.font` checks the name.
  `GRASS_FONT` (name or a full `.ttf` path), `GRASS_ENCODING`,
  `g.mkfontcap -s extradirs=` and the root-owned default target are covered too.
- [x] Legibility section in `colour-tables.md`: the surveyed contrast counts with
  their exact definition (against white paper, every colour the style can put on
  paper), per-theme ink statistics measured over the 11 compiled styles (water
  median hue 180 and 59 % under 3:1, vegetation palest at 89 %, relief the darkest
  area theme at 3.71 median, lettering the only theme with nothing under 3:1), the
  near-duplicate ink counts (`ign_attenue` 120 of 630 pairs within 30/255 vs
  `atkis_sk25` 0 of 136), and what each convention costs in GRASS (halo, casing
  pass, oblique fontcap face, one call per size band, lightened ink for alpha).

- [x] Runtime gate for the assets: `scripts/check_render_runtime.sh` runs in a GRASS session,
  builds the area and point specimens (all 149 class codes, `cls` + `name` filled), runs every
  sheet with the env its header prescribes and measures each plate. Current state: **11/11 on
  areas** (40-50 kB plates with 400-600 distinct colours), **3/3 on the point specimen** for
  the icon-heavy sheets (91-101 kB, 1 423-1 800 colours), the `.pdf` row showing the vector
  surface keeping only the last call (266 335 B, 24 410 ink px of paper, 316 image XObjects),
  and the `GRASS_RENDER_FILE_READ` pair the pages quote (32 295 B / 18 810 / 259 against
  46 426 B / 624 427 / 556 for `render_ign_classique.sh` and the same specimen).
  `SECTIONS=contrast,areas,points,pdf` subsets it, `ONLY=` picks sheets, the exit code is the
  failure count.
- [x] Print tier in `psmap-print.md`: the `ps.map` instruction grammar (every styled
  keyword opens a block read to a lone `end`), `paper`/`maploc`/`border`/`scale`
  geometry (`scalebar` refused in lon/lat), the **22** EPS fill patterns of
  `$GISBASE/etc/paint/patterns` with `$GISBASE` expansion inside `pat`, cased
  (`hcolor`/`hwidth`) and dashed (`style`) and offset lanes, at true `scale 1:25000`.
  Measured with a scratch sheet: rc 0, 26 565 B PS **with** `setpagedevice`, 8 867 B
  through `ps2pdf`. Finds: `vpoints symbol=` is unchecked at parse
  (`r_vpoints.c:186-190`) and resolves via `S_read()`/`G_find_file()`, so the palette
  glyphs draw here without `d.vect`'s list hack; `ps2pdf` over a missing input exits 1
  yet leaves a well-formed 2 580-byte one-page PDF; and the report's "size in points"
  is wrong — `size` multiplies the symbol's designed size (`ps.map.md`,
  `ps_vpoints.c:142-179`, exact mm conversion `TODO verify`).
- [x] The only working alpha recipe, in `output-composition.md`: one `.ppm` + `.pgm`
  pair per translucent class (`lib/pngdriver/write.c:25-28` writes the mask only in
  the `.ppm` branch — a `.png` name produces none) composited with `g.pnmcomp
  opacity=`, measured exact (50 % blue over red = `127:0:126`; `g.pnmcomp` writes PPM
  whatever the `output=` name). It is the wxGUI's own recipe
  (`gui/wxpython/core/render.py:655-688`), and the driver proves there is no
  `alpha=`: `Cairo_Color` hardcodes 1.0 (`lib/cairodriver/color.c:25-33`).

Open in this section now: nothing structural. `d.grid -g/-w` (geographic grids)
and the `wx0-7` monitors were only checked to exist and start, not measured.

## 3. Addon harvest coverage: the Planetary toolbox is missing — done (V)

`corpus/addons` had **zero `p.*` pages**: `dev_addon_dirs()` only took top-level
`~/dev/<module.name>` folders, `grass-addons*` mirrors and installed addons, so
`~/dev/Planetary` (68 module Makefiles with `PGM`) and `~/dev/Planetary-dev` (54)
were never discovered.

- [x] Nested addon folder discovery (`harvest_addons.py`, `dev_addon_dirs()` rule
    1b): any folder whose Makefile carries `PGM = <module.name>` is that module's
    addon folder, up to 4 path parts below its repo root, plus explicit roots via
    `GRASSGIS_ADDON_ROOTS` (`os.pathsep`-separated). Two exclusions, both measured:
    GRASS core checkouts (`lib/gis` + `raster` + `display` + `include` signature —
    `grass` *and* `grass_latest_branch` are core trees here) and `grass-addons*`
    mirrors (rules 2/3 own those; a deep scan would give their modules the wrong
    "local-only" label). Depth-0 module folders of a repo stay with rule 1, and
    `backup*` trees are ignored.
- [x] Re-harvest: **891 modules** in `corpus/addons` (was 766, **+126 pages**),
    378 local-only. All 68 `p.*` pages exist with exact provenance (`p.caminfo` →
    `Planetary-dev: nested folder`, `p.visibility.earth` → `r_Landing_Planet`), the
    interface parsed from the C `G_define_module` blocks (`p.caminfo` 4 options) and
    the repo manpage included. A first run labelled 550 **core** modules as addons
    (`d.vect`, `g.region`, …, plus junk `test`/`test_main`/`simpson`/`topocheck`
    from core test folders) via `grass_latest_branch`; the core-tree signature ends
    that, and the page prune removed all 521 stale pages.
- [x] The same sweep covers the other repos: `grassAddonsIHyperDev` (565 variants —
    `v.civil`, `v.gsflow.*`, `i.hyper.*`), `community/` GitHub-org addon mirrors
    (334 variants — mundialis, baharmon, OSGeo …), `r_Landing_Planet` (22),
    `i.hypro` (2). The `i.hyper.*` top-level repos were fine already (`module_name`
    resolves `$(PGM).py`); their `grassAddonsIHyperDev` siblings were not.

Open here: nothing structural. The registry keeps every variant path; a page file
shows the variant that won the write (last in harvest order) while `addons.json`
keeps them all — worth a "variants" line on the page someday.

## 4. Backlog carried from README_for_LLM.md section 7

- [ ] C API cards flatten long prototype lists; group by lib/purpose.
- [ ] `harvest_addons.py` does not parse wxGUI `toolboxes.xml` toolchains
    (core GUI addons under `grass-addons/src/gui`).
- [ ] Radar / InSAR recipe coverage is thin, though several local `i.sar.*`
    and `insar_*` repos in `~/dev` deserve workflow pages.
- [ ] Serve corpus pages as MCP **resources** in addition to tools.
- [ ] `/usr/lib/grass84` manuals are not merged (older 8.4 series - decide
    whether a separate section is worth it at all).
- [ ] 56 `TODO verify` marks remain in the hand-written pages
    (`grep -rc "TODO verify" corpus/languages corpus/architecture corpus/recipes`);
    these are the natural first fixes when a claim can be checked.
- [ ] Search nuance: FTS now ANDs every word, so `search "d.vect dash"` returns
    nothing when no page holds all three. Consider an OR-ranked fallback when
    the AND is empty, or prefix-wilding the last token.

## 5. Polish

- [x] `pyproject.toml` `description` aligned with the one-liner in
  `mcp_server.py` and `README.md`.
- [x] Pre-existing `ruff check` findings in `src/grassgis/api.py` (import order)
    and `src/grassgis/clients.py` (`subprocess.run` without `check` x4,
    unused unpacked variable). The repo gate is `ruff format`. **All 23 findings
    cleared, `ruff check` clean**: `check=False` made explicit on the 7 tolerant
    `subprocess.run` calls (return codes already inspected), ISC004 implicit
    concatenations parenthesised, PIE810 `startswith`/`endswith` merged to a
    tuple, the unused import/unpacked variable gone, and the two deliberate
    catch-alls (`clients.py` per-client config so one broken file cannot stop the
    others; `dump_python_api.py` importing arbitrary module code) kept and marked
    `noqa: BLE001` with the rationale.
- [x] `.gitattributes` marking `corpus/manuals/**`, `corpus/addons/**` and
    `src/grassgis/data/*.json` as `linguist-generated`, so GitHub diffs of a
    50 MB generated tree stay readable. Also `corpus/api/**` and
    `corpus/modules/**` (same rationale: the three named trees are 55 MB).
- [x] The render scripts link glyph dirs into `$GISBASE/etc/symbol` and leave
    the symlinks behind. Now a `trap _mapstyle_unlink EXIT` in the preamble
    (`SYMBOL_LINK_TPL` in `build_cartography.py`, 11 relays regenerated) removes
    **its own** links again on exit — only when they still point at that run's
    `GLYPHS=` — so concurrent sheets keep theirs and the install accumulates
    nothing. Measured: `render_ign_classique` drops its link on exit and the plate
    is unchanged at the quoted 46 426 B / 624 427 ink / 556 colours. The 10
    pre-trap leftovers in `$GISBASE/etc/symbol` were removed by hand afterwards.

## 6. Bugs and inconsistencies in this GRASS (upstream)

Everything here was **measured on `/usr/local/grass86` (8.6.0dev)** and is
written up with its evidence in the practice page named in brackets. None has
been checked against the GRASS issue tracker yet: search first, then file. Items
are grouped by what they cost you - silent wrong output and crashes first.

### Silent wrong output (the dangerous ones)

- [ ] **Layers do not stack on a vector surface, and nothing says so.**
  `init_file()` forces `do_read = do_map = 0` for `.pdf`/`.ps`/`.svg`
  (`lib/cairodriver/graph.c:184-187`), so `GRASS_RENDER_FILE_READ=TRUE` is
  silently ignored and a 156-call plate keeps only its last call: 24 410 ink px
  and 257 colours of a legend on empty paper, rc 0, no message. Warn when the
  variable is set and dropped. [output-composition]
- [ ] **`GRASS_RENDER_FILE_READ` must be exactly `TRUE`** - `true`, `1`, `yes`
  mean "start from a blank page" (`strcmp(p, "TRUE")`, `cairodriver/graph.c:181`
  and `pngdriver/graph_set.c:118`). Accept the usual truthy spellings or warn
  on an unrecognised one. [output-composition]
- [ ] **`r.colors` accepts a three-number rule line and paints the wrong
  colour**: `0 100 255:0:0` is taken as value 0 with colour `100:255:0`, the
  trailing field ignored (`lib/raster/color_rules.c:64-70`); only a field that
  is not a valid colour is refused. Any class table in "min max colour" form is
  silently mis-painted. Reject the extra field. [colour-tables]
- [ ] **An unresolvable `font=` falls back to `romans` silently** - identical ink
  to `font=romans`, rc 0, no message (and `font=` is a fontcap name, not a
  fontconfig family). Warn once. [type-labels]

### Crashes

- [ ] **`d.legend.vect` segfaults on a legend row with fewer fields than
  expected**: `draw.c:89-90` does `type_str = G_store(tokens[7])` with no count
  check, so a comment, a blank line or a short row is `SIGSEGV` (all three
  modes measured). Check `G_number_of_tokens()` first. [legends-layout]
- [ ] **A `COLOR` line outside a `STRING`/`POLYGON` part crashes the symbol
  reader** (`munmap_chunk(): invalid pointer`, measured), while a coordinate
  loose in a `RING` and a `COLOR` value written `r:g:b` are merely refused -
  one grammar slip is fatal when the rest are diagnostics.
  (`lib/symbol/read.c:304-440`) [grass-styling]
- [ ] **`r.blend -c` breaks whenever `r.composite` is replaced**: it stamps the
  single `output=` map it expects (`scripts/r.blend/r.blend.py:112-134`) and a
  drop-in `~/dev/r.composite` here writes `out.r/.g/.b` instead, so
  `r.blend -c` dies with `ERROR: Raster map <blc> not found in current mapset`
  + `CalledModuleError`, leaving the three band maps behind. Check the output
  exists / name the map it wants. (The local addon is tracked separately in
  §7.) [output-composition]

### Output path and page geometry

- [ ] **The ps driver emits no `setpagedevice`**, so ghostscript pages the sheet
  from its own default (612×792 pt) unless `-sPAPERSIZE=a4 -dFIXEDMEDIA` is
  passed, while `GRASS_RENDER_PS_PAPER=a4` only moves the driver's BoundingBox
  (`36 1467 560 770`) instead of the page. [output-composition]
- [ ] **`IMMEDIATE=ps` writes PostScript whatever the name says**: `x.pdf` comes
  out as `%!PS`, unlike cairo where the extension is the format switch. Refuse
  or warn on a mismatch. [output-composition]
- [ ] **All text on a vector surface is a ~72 ppi bitmap** - 11 glyphs = 11
  images + 11 soft masks (33 with `-b`), `pdftotext` empty, and a legend-only
  PDF still carries 316 image XObjects. Use cairo's text path. [output-composition]
- [ ] **`d.out.file` writes nothing and corrupts the replay log**: its source
  only appends its own command line to the monitor's `cmd` file, **without a
  trailing newline** (`scripts/d.out.file/d.out.file.py:42-57`), so headless
  there is no file at all and the queue's last two lines fuse. Its `format=`
  list is `png,jpg,bmp,gif,tif` - no `pdf`/`ps`/`svg` (which cairo can write) and
  three formats no driver here writes. [output-composition]

### Value lists and option semantics

- [ ] **`icon=` only accepts symbols installed under `$GISBASE/etc/symbol`**:
  `icon_files()` (`display/d.vect/main.c:528`, list built at 523-550) builds the
  closed option list from that one directory, while the reader `S_read()` would
  resolve a mapset or `GIS_DATA_PATH` file through `G_find_file()`. Result:
  `Value <x/g> out of range for parameter <icon>` and a symlink into the install as
  the only workaround. Build the value list from the same search path the reader
  uses. `ps.map`'s `vpoints symbol=` has no such list and draws these glyphs fine
  ([psmap-print]). [grass-styling]
- [ ] **`d.vect type=auto` is refused** (`Legal range:
  point,line,boundary,centroid,area,face`) though the *omitted* default is
  `point,line,area,face` - so `boundary` and `centroid` are silently skipped by
  a call that names no `type=`, and the legacy `type=boundary+centroid` is
  refused as well (440 calls rewritten during ingest). Accept `auto`, and state
  the default in the manual. [grass-styling]
- [ ] **`icon_area=0`/`icon_line=0` abort the call** (`Value <0> out of range for
  parameter <icon_area>`) though those options take a *symbol name*, so `0`
  reads as "no symbol"; the intent "keep this layer out of the legend" needs the
  `-s` flag instead (the `atkis_sk25` sheet alone carried 122 such calls, all
  rewritten during ingest). Accept a
  sentinel value like `none`. [grass-styling]
- [ ] **`d.frame` records geometry that nothing headless applies** - only the
  wxGUI reads the frame list (`scripts/d.frame/d.frame.py`), and a headless
  frame at `at=0,18,55,98` still draws its layer at the default corner while
  `GRASS_RENDER_FRAME=t,b,l,r` does place it. Either apply the frames headless or
  document the option as GUI-only. [output-composition]
- [ ] **`d.mon start=html output=X` writes an image map to `X`, not an image**
  (72 bytes of `<MAP NAME="map"><AREA …>`, `lib/htmldriver/graph_set.c:79-95`)
  while the `output=` help only says "Ignored for 'wx' monitors". Name the
  driver HTMLMAP in the help, or write the image too. [output-composition]
- [ ] **`d.mon -u` is the only way to continue an existing file and `--overwrite`
  silently erases it to white** (`display/d.mon/start.c:47-56`), and `d.erase` in
  a queue additionally truncates the `cmd` log (so what a redraw would restore is
  half of it). Promote `-u` into the obvious place, or make `--overwrite` stop
  erasing content it is not being asked about. [output-composition]

### Checked and *not* bugs (do not re-file)

- [x] `r.mapcalc` with `x()`/`y()`: `400 + 300*sin(x()/120.0) +
  250*cos(y()/150.0)` produced an all-NULL map twice during the writing of the
  fifth page — but that does **not** reproduce: fresh run gives n=400, min
  650.15, max 658.51. The empty map was the scratch session's region, not the
  expression. `e()` and `n()` are a `Parse error`, `x`/`y` bare are `Invalid map
  <x>` — both correct. The trap is real and documented (check `r.info -r` and
  `r.univar -g` on any suspiciously flat layer) but there is no upstream bug.
  [output-composition]
- [x] `g.list mapset=CURRENT` — the earlier note "returns nothing" was wrong: it
  is `ERROR: Mapset <CURRENT> does not exist`. Mapset names are literal and the
  current one is taken by default; nothing to fix.

## 7. User side

- [ ] **`~/dev/r.composite` shadows core `r.composite` and breaks `r.blend -c`.**
  `/usr/local/grass86/bin/r.composite` is that addon, and its default now writes
  `out.r/.g/.b` instead of one true-colour map, while `r.blend.py:112-134` asks for a
  single `output=` and then stamps it: `ERROR: Raster map <blc> not found in current
  mapset` + `CalledModuleError`, rc 1, with `blc.r/.g/.b` left behind (`r.blend` without
  `-c` is fine, and `-p` still gives one palette map). The addon's own README lists
  `r.blend` under "See also" with no compatibility note. Either add that note or keep
  the addon under another name (`r.composite.rgb`); this corpus documents the trap in
  `cartography/output-composition` and `cartography/legends-layout`.
- [x] Committed and pushed (`693a143 update`, `origin/main` in sync, working
  tree clean; 3 567 tracked files).
- [ ] Restart OpenCode, Mistral Vibe and Claude Code: the running MCP servers
    still hold the pre-fix `corpus.py` and the pre-`mapstyle` tool list, so
    dotted-name search, the recovered addon pages and `grass_mapstyle` stay
    invisible to them until they respawn. All three spawn
    `/home/yann/dev/MCP_GRASSGIS/.venv/bin/grassgis-mcp` from an editable
    install (OpenCode `opencode.json`, Vibe `~/.vibe/config.toml`, Claude Code
    user scope), so a plain restart picks up the new code - no reinstall.
- [x] `~/dev/update.sh` ends with `grassgis build all`, reachable through the
    `~/.local/bin/grassgis` symlink - and since section 1 landed, that rebuild
    refreshes `corpus/cartography/` too (it skips quietly on a machine without
    the map-styles report).
