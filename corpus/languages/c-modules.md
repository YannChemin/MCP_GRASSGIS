# Writing a GRASS module in C

A C module is a standalone binary in the module family tree (e.g.
`raster/r.univar/r.univar_main.c`); it declares its CLI through libgis's
`G_parser`, then does the work. All prototypes cited are in
`$GISBASE/include/grass/defs/*.h`, structs in `grass/gis.h`,
`grass/vect/dig_structs.h`. Reference implementation: `r.univar`
(`~/dev/grass/raster/r.univar/r.univar_main.c`).

## main() anatomy

```c
#include <grass/gis.h>
#include <grass/glocale.h>   /* _() */
#include <grass/raster.h>

int main(int argc, char *argv[])
{
    struct GModule *module;
    struct Option *in, *out;

    G_gisinit(argv[0]);

    module = G_define_module();
    G_add_keyword(_("raster"));
    G_add_keyword(_("statistics"));
    module->label = _("Univariate statistics");
    module->description = _("...");

    in  = G_define_standard_option(G_OPT_R_MAPS);
    out = G_define_standard_option(G_OPT_R_OUTPUT);
    out->required = NO;                     /* fields may be overridden */

    if (G_parser(argc, argv))
        exit(EXIT_FAILURE);

    /* ... work using in->answers / out->answer ... */

    exit(EXIT_SUCCESS);
}
```

Verified pattern from `r.univar_main.c:155–180`: `G_gisinit(argv[0])` first
(defs/gis.h), `G_define_module()` + `G_add_keyword()` (defs/gis.h:657/665),
then per-option definition, then `if (G_parser(argc, argv))
exit(EXIT_FAILURE);`. `G_parser` answers all the machine-interface flags itself
and never returns on them (`--help`, `--interface-description`, ...).

## The three structs (`grass/gis.h`)

- `struct Option` (gis.h:562): `key`, `type`, `required`, `multiple`,
  `options` (comma list/range), `opts` (parsed options array), `key_desc`
  (usage placeholder), `label`, `description`, `descriptions` (`;`-separated
  per-option-value descriptions), `answer`, `def`, `answers` (multiple),
  `next_opt`, `gisprompt`, `guisection`, `guidependency`, `checker`
  (validation callback), `count`.
- `struct Flag` (gis.h:593): `key`, `answer` (0/1), `suppress_required`,
  `suppress_overwrite`, `label`, `description`, `guisection`, `next_flag`.
- `struct GModule` (gis.h:610): `label`, `description`, `keywords`
  (`const char **`, filled by `G_add_keyword`), `overwrite`, `verbose`.
  There are no `GOption`/`GFlag` typedefs — it is `struct Option`/`struct Flag`.

## Standardized options and flags

- `typedef enum { ... } STD_OPT` (gis.h:~250–345): `G_OPT_R_MAP`,
  `G_OPT_R_MAPS`, `G_OPT_R_OUTPUT`, `G_OPT_R3_TYPE`, `G_OPT_V_INPUT/OUTPUT`,
  `G_OPT_V_FIELD`, `G_OPT_DB_WHERE/SQL/TABLE/COLUMN(S)/KEYCOLUMN`,
  `G_OPT_F_INPUT/OUTPUT`, `G_OPT_M_UNITS/COLR/NULL_VALUE/NPROCS/SEED`,
  `G_OPT_MEMORYMB`, `G_OPT_STDS_*`, ... Retrieve with
  `G_define_standard_option(int)` (defs/gis.h:660) — the returned `struct
  Option *` may then be tweaked (`r.univar` turns `G_OPT_R_MAP` into `zones`
  via `->key = "zones"`).
- Gotcha documented in gis.h itself: adding an enum value requires updating
  `STD_OPT_STRINGS[]` in `general/g.parser/standard_option.c` (keeps
  `g.parser` in sync).
- `STD_FLG` (gis.h:367): only `G_FLG_V_TABLE`, `G_FLG_V_TOPO` today; via
  `G_define_standard_flag(int)` (defs/gis.h:661).
- Interface constraints: `G_option_exclusive()`, `G_option_requires()`,
  `G_option_requires_all()`, `G_option_excludes()`, `G_option_collective()`
  (defs/gis.h:673–679, implemented in `parser_dependencies.c`) instead of
  hand-rolled if-checks — they give proper Usage/--ui behaviour.

## i18n `_("...")` cautions

- `_()` is the gettext macro from `grass/glocale.h`; wrap every user-visible
  string: `description`, `label`, `answers` descriptions, `guisection`,
  messages.
- Do **not** wrap: `key` names, `options=()` value lists (they are parsed —
  `compare` against `opt->answers`), `gisprompt`, environment/SQL strings.
- `_()` must not appear in static initializers (translation needs `G_gisinit`
  locale setup first) — assign in code, as `r.univar` does. Keep format strings
  translatable-safe: `G_fatal_error(_("Unable to open <%s>"), name)`.

## Messaging and exit codes

- `G_message`, `G_verbose_message`, `G_warning`, `G_fatal_error`
  (defs/gis.h:350–356, printf attributes). `G_fatal_error` terminates with
  `EXIT_FAILURE` (=1) unless a custom handler is installed with
  `G_set_error_routine` (defs/gis.h:359, lib/gis/error.c:153–185).
- `G_verbose()`/`G_verbose_min()/std()/max()` (defs/gis.h:873–876) gate
  progress output; always honour `module->verbose`/`--q`.
- Convention: `main` returns/exits 0 on success, 1 (`EXIT_FAILURE`) on any
  `G_fatal_error`; do not invent other codes — wrappers check only zero/non-zero.

## Raster I/O

```c
int fd = Rast_open_old(name, mapset);          /* defs/raster.h:446 */
DCELL *buf = Rast_allocate_d_buf();            /* :19  (c/f/d variants) */
for (int row = 0; row < Rast_window_rows(); row++) {
    Rast_get_row(fd, buf, row, DCELL_TYPE);    /* :328 typed via DCELL_TYPE */
    ...
}
Rast_close(fd);

int wfd = Rast_open_new(out, DCELL_TYPE);      /* :460 */
Rast_put_row(wfd, buf, DCELL_TYPE);            /* :469 */
```

- Cell value types: `CELL` (int), `FCELL` (float), `DCELL` (double) +
  `RASTER_MAP_TYPE` (`CELL_TYPE`, `FCELL_TYPE`, `DCELL_TYPE`) — `grass/gis.h`.
- Typed row getters exist as `Rast_get_c_row`/`Rast_get_d_row` (defs/raster.h:329/331)
  and `_nomask` variants (:324–327). **Names with `_raster_` infix
  (`Rast_get_c_raster_row`) only exist as legacy `G_*` calls** in ancient
  code; TODO verify before using that spelling.
- `Rast_get_row` applies the MASK (raster `MASK`); use
  `Rast_get_row_nomask` to see through it.
- Nulls: `Rast_is_null_value(buf+col, DCELL_TYPE)`,
  `Rast_set_null_value(buf, n, type)`, `Rast_set_c_null_value` (defs/raster.h:421–425).
- Regions: the current *computation region* governs `Rast_window_rows()`/
  `cols()` and on-the-fly resampling; the *map's* extent is read with
  `Rast_get_cellhd` and can differ — `Rast_set_window(struct Cell_head *)`
  (defs/raster.h:581) switches the window deliberately (call carefully, it
  invalidates buffered rows).
- Colors: `Rast_write_colors(name, mapset, &colors)` / `Rast_read_colors`
  (defs/raster.h:257/198), `struct Colors` in `grass/colors.h`.

## Vector I/O + attributes

```c
struct Map_info Map;
struct line_pnts *Points = Vect_new_line_struct();
struct line_cats  *Cats   = Vect_new_cats_struct();

if (Vect_open_new(&Map, out, 0) < 0)           /* defs/vector.h:239 */
    G_fatal_error(...);

Vect_append_point(Points, x, y, z);
Vect_cat_set(Cats, 1, cat);
Vect_write_line(&Map, GV_LINE, Points, Cats);  /* defs/vector.h:265 */

/* attributes: bind layer 1 -> table */
Vect_add_dblink(&Map, 1, "out", "out", "cat", G_mapset()); /* :92 */
/* then db_* (grass/dbmi.h): db_init_string, db_open_database,
   db_open_cursor, db_set_string ... or build a table with Table API */

Vect_build(&Map);       /* defs/vector.h:247 — do NOT skip for new maps */
Vect_close(&Map);
```

- Reading: `Vect_open_old(&Map, name, mapset)` (:233) is level-1 (header+coor);
  topology consumers need level 2 and `Vect_read_line(&Map, Points, Cats, line)`
  (:275, marked *Level 2 only*). `Vect_open_old_head` (:236) skips data.
- Types: `GV_POINT/GV_LINE/GV_BOUNDARY/GV_CENTROID`; `struct line_pnts`,
  `struct line_cats`, `struct Map_info`, `struct bound_box`
  (grass/vect/dig_structs.h:1231/62).
- Layers: `Vect_get_field(&Map, field)` (:105) -> `struct field_info`
  (table, key, database, driver); missing layer returns NULL — handle it.
- `Vect_write_line` returns the line offset (`off_t`); handle -1.

## Building a single-file module

```make
# Makefile — also what g.extension consumes (see make-and-cmake.md)
MODULE_TOPDIR = /usr/local/grass86      # or path to a GRASS source/build dist
PGM = r.mything
include $(MODULE_TOPDIR)/include/Make/Module.make

default: cmd html
```

`include/Make/Module.make` (verified) compiles `$(PGM).c` into
`$(BIN)/$(PGM)$(EXE)` via `$(call linker)`, installs `ETCFILES` beside it, and
builds the html/md/man docs. Multi-file modules set `OBJS = a.o b.o` (become
`ARCH_OBJS` through `Compile.make`). Keep the directory named like the module
(`r.mything/`) when sitting in `src/raster/` of grass-addons or standalone on
disk — `g.extension` then handles compile + install
(`grass --tmp-project XY --exec g.extension extension=r.mything
url=/path/to/dir`).
