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
type-labels,legends-layout}.md` plus the `cartography/README.md` index. The
facts that were guesses are now either measured or gone:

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

Still worth writing (each needs its own verification pass, none is claimed
anywhere today):

- [ ] A fifth page for output and composition: `d.mon start=cairo|png|ps|html`
  with `width/height/resolution/output`, `d.out.file format=`, `d.frame`
  sub-frames for multi-panel sheets, `d.grid`, `d.redraw`, `d.colortable -n`,
  `d.shade`+`r.relief` and `r.blend percent` for relief (all present on this
  build - `--help` checked - but untested for behaviour).
- [ ] Font plumbing: `d.font`, `d.fontlist`, `g.mkfontcap extradirs=`,
  `GRASS_FONT`, and what happens when `font=` does not resolve.
- [ ] The survey's legibility rules as a page section (ink-vs-paper 3:1 counts
  per palette are measured already; the "brown for relief / blue italic for
  water" conventions and what they cost are only sketched in `type-labels.md`).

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
