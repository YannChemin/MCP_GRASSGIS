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

Open in this section now: nothing structural. `d.grid -g/-w` (geographic grids)
and the `wx0-7` monitors were only checked to exist and start, not measured.

## 3. Addon harvest coverage: the Planetary toolbox is missing (V)

`corpus/addons` has **zero `p.*` pages**. `dev_addon_dirs()` only takes
top-level `~/dev/<module.name>` folders, `grass-addons*` mirrors and installed
addons, so `~/dev/Planetary` (68 module Makefiles with `PGM`) and
`~/dev/Planetary-dev` (54) are never discovered.

- [ ] Discover nested addon folders by their Makefile `PGM` matching a module
    name, or take an explicit `GRASSGIS_ADDON_ROOTS` list including `Planetary`.
- [ ] Re-harvest and confirm `p.caminfo`, `p.mineral.indices`, `p.visibility.earth`
    and friends appear with correct provenance; count the new modules.
- [ ] Same sweep for other repos: any folder with a `PGM` whose page is missing
    (the `i.hyper.*` family is fine - those resolve to `$(PGM).py`).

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
- [ ] Pre-existing `ruff check` findings in `src/grassgis/api.py` (import order)
    and `src/grassgis/clients.py` (`subprocess.run` without `check` x4,
    unused unpacked variable). The repo gate is `ruff format`.
- [ ] `.gitattributes` marking `corpus/manuals/**`, `corpus/addons/**` and
    `src/grassgis/data/*.json` as `linguist-generated`, so GitHub diffs of a
    50 MB generated tree stay readable.
- [ ] The render scripts link glyph dirs into `$GISBASE/etc/symbol` and leave
    the symlinks behind. Harmless here (that tree is user-writable and the names
    are namespaced `mapstyle_*`), but a `trap` cleanup - or a copy into a
    `GLYPHS=`-specified directory the user owns - would be tidier.

## 6. User side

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
