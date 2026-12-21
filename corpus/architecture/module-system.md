# The module system: G_parser, interface descriptions and the standard flags

Every GRASS module — C binary, Python or shell script — presents one interface
machinery: `G_parser` in `lib/gis/parser.c` (+ `parser_standard_options.c`,
`parser_interface.c`, `parser_json.c`, `parser_md*.c`, `parser_html.c`,
`parser_rest.c`, `parser_wps.c`, `parser_script.c`, `parser_dependencies.c`,
`parser_help.c`). It validates the command line, answers the machine-readable
descriptions from `--interface-description` and friends, and drives the
auto-generated GUI dialogs. Verified behaviour below was reproduced with
`grass --tmp-project XY --exec r.univar ...` on 8.6.0dev.

## Interface description (XML) and the DTD

- `module --interface-description` prints the task as XML validated against
  `grass-interface.dtd` (`<!DOCTYPE task SYSTEM "grass-interface.dtd">`),
  shipped at `gui/xml/grass-interface.dtd` in the source and
  `$GISBASE/gui/xml/grass-interface.dtd` installed. Structure: `<task name>`,
  `<label>`, `<description>`, `<keywords>`, `<flag>`* (`key`,`label`,
  `description`,`guisection`,`default`,`required`,`suppress_required`...),
  `<parameter>`* (`key`,`type`,`required`,`multiple`,`default`,
  `<value>`* options range, `keydesc`, `gisprompt`, `guisection`,
  `description`, `descriptions`...).
- Consumers: pygrass `Module.__init__` runs `Popen([cmd,
  "--interface-description"])` (`python/grass/pygrass/modules/interface/module.py:572`),
  the wxGUI dialog generator, `g.modeler`, `grass.tools`/jupyter's
  `ToolFunctionResolver`, and `scripts/g.extension`'s parsing.
- The full battery of early-exit interfaces (checked at
  `parser.c:482–545`, all `exit(EXIT_SUCCESS)` after printing):
  `--interface-description`, `--html-description`, `--rst-description`,
  `--md-description`, `--wps-process-description`, `--script` (shell
  boilerplate generator, `G__script`), `--help-text` (machine-readable usage),
  `--help`. `--json` sets a modifier consumed after parsing
  (`parser.c:536/677`, `G__json()` in parser_json.c) — it emits a JSON dump of
  the resolved invocation (`module`, `id`, `inputs:[{param,value}]`), e.g.
  `r.univar --json map=elev`.
- Spelling traps (verified on 8.6.0dev): `--md`, `--wikipage`,
  `--json-description`, `--interface-description=` variants are *not*
  recognized — they fall through to the usage text with exit 1. Only
  `--json` exists for JSON.

## Standard flags

The `--help` usage line lists `--overwrite --help --verbose --quiet --ui
--qtui` (verified `r.univar --help`). Implementation notes from `parser.c`:
`--o/--overwrite` -> `st->overwrite`, `--v/--verbose` -> max verbosity and
`putenv("GRASS_VERBOSE=...")`, `--q/--quiet` (conflicts with `--verbose`:
"Use either --quiet or --verbose flag, not both"), plus `--qq`-style
superquiet accepted by `gs.make_command`. `--ui`/`--qtui` pop the auto-generated
dialog instead of running. Remember the derivation contract: `--o/--q/--v`
become `GRASS_OVERWRITE`/`GRASS_VERBOSE` for the whole subprocess tree.

## Definitions in code (C view)

```c
struct Option *in = G_define_standard_option(G_OPT_R_MAPS);  /* defs/gis.h:660 */
struct Flag   *fl = G_define_standard_flag(G_FLG_V_TOPO);    /* defs/gis.h:661 */
struct GModule *module = G_define_module();                  /* defs/gis.h:657 */
G_add_keyword(_("raster"));                                  /* defs/gis.h:665 */
if (G_parser(argc, argv)) exit(EXIT_FAILURE);
```

- `struct Option` (grass/gis.h:562): `key type required multiple options opts
  key_desc label description descriptions descs answer def answers next_opt
  gisprompt guisection guidependency checker count`; `struct Flag` (:593):
  `key answer suppress_required suppress_overwrite label description guisection
  next_flag`; `struct GModule` (:610): `label description keywords overwrite
  verbose`.
- Standard options: `typedef enum {...} STD_OPT` (gis.h:~250–345) —
  `G_OPT_R_MAP(S)/INPUT(S)/OUTPUT(S)`, `G_OPT_R3_*`, `G_OPT_V_*`,
  `G_OPT_DB_*`, `G_OPT_F_*`, `G_OPT_M_*`, `G_OPT_MEMORYMB`, `G_OPT_STDS_*`...
  **Sync gotcha documented in gis.h**: new enum values must be appended to
  `STD_OPT_STRINGS[]` in `general/g.parser/standard_option.c` or `g.parser`
  shells lose them. `STD_FLG` (gis.h:367–379) currently only `G_FLG_V_TABLE`
  (no table) and `G_FLG_V_TOPO` (no topology).
- Constraints are declarative: `G_option_exclusive/requires/requires_all/
  excludes/collective` (defs/gis.h:673–679, parser_dependencies.c) — they alter
  Usage output and GUI state, and make missing-input errors uniform.

## gisprompt and GISBASE-independent prompting

- `gisprompt` is the triplet `age,element,desc`, split by
  `G__split_gisprompt` (parser.c:1835): `age` = `old|new|any` (does the named
  element pre-exist), `element` = a GRASS element name (`cell`, `vector`,
  `grid3`, `window`, `group`, `cellhd`, ...) or literally `element` for a
  generic picker, `desc` = prompt category (`raster`, `vector`, `3d-raster`...
  for the GUI widget selection).
- Effects: (a) the GUI chooses the right file-picking widget *abstractly* — no
  caller ever touches `$GISDBASE` layout; (b) `G__uses_new_gisprompt`
  (parser.c:913) + the existence check at :1739 implement overwrite
  protection for `age=new` answers ("element already exists"); (c) `--ui`
  dialogs sequence prompts in `required` order.
- Script variant: the same triplet is written as `# % gisprompt: old,cell,raster`
  (see [shell-script-modules](../languages/shell-script-modules.md)).

## guisection, keydesc, labels — the auto-GUI layer

- `guisection` (`;`-delimited hierarchical tab path) groups options/flags into
  notebook tabs ("Required"/"Options" default for unset); `key_desc` renders
  the usage placeholder (`input=filename`); `label` short vs `description`
  long text; `descriptions` (semicolon-separated `value;desc` pairs, see
  `r.univar format=` for a live example) document individual option values in
  the dialog. The wxGUI builds the dialog straight from the XML — one reason
  not to hand-parse `--help` text anywhere.

## Keywords, categories and the tag trees

- `G_add_keyword()` fills `<keywords>` in the interface XML. Those keywords:
  (a) drive the wxGUI module tree (`gui/wxpython/xml/module_tree.xml` +
  `module_tree_menudata.xml`, DTD `module_items.dtd`) and the toolbox entries
  (`toolboxes.xml`), (b) generate the keyword cross-reference pages in the docs
  (mkdocs tags: `$GISBASE/docs/mkdocs/overrides/fragments/tags`).
- A "tags.md" tree per se is not present in `~/dev/grass` or `$GISBASE` — TODO
  verify what external doc mentions it; locally the tag machinery is the DTDs +
  `module_tree.xml` + the mkdocs tags fragment above.

## Exit codes and error convention

- `G_fatal_error` -> `exit(EXIT_FAILURE)` (i.e. 1) unless replaced via
  `G_set_error_routine` (lib/gis/error.c:153–185, defs/gis.h:354/359).
- Parse failure: canonical module code is
  `if (G_parser(argc, argv)) exit(EXIT_FAILURE);` — same 1. Success = 0.
  No other exit codes are contractual; `within-call` severity travels via
  `GRASS_VERBOSE` and stderr, not codes. Python mirrors this:
  `CalledModuleError` for non-zero children; `gs.fatal()` exits 1.
