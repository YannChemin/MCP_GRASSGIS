# d.osint

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/d.osint`
> **Language**: make, python. Entry point: `d.osint.py`.
> **Status**: local source; not necessarily published online.

Query and display OSINT geographic observations from the local OSINTDB GeoPackage.

## Interface (from parser directives / C definitions)

Flags:

- `-o` Override dataset projection check (passed through to v.in.ogr)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| gpkg | string | no |  |  | Path to the OSINTDB GeoPackage |
| scheme | string | no |  |  | Vocabulary to search under (used together with search=) |
| search | string | no |  |  | Substring to match within the chosen scheme, e.g. "Airfield" |
| group | string | no | yes |  | Filter by canonical taxonomy group(s) |
| subgroup | string | no | yes |  | Filter by canonical taxonomy subgroup(s) |
| subsubgroup | string | no | yes |  | Filter by canonical taxonomy subsubgroup(s) |
| type | string | no | yes |  | Filter by canonical taxonomy type(s) |
| output |  | no |  | osint | Name for the imported vector map |
| format | string | no |  | symbols | symbols renders each category with its icon; attributes only prints the matching attribute table |
| size | integer | no |  | 20 | Symbol size in format=symbols mode |

## Source map

- `d.osint.py`: `slug@123`, `resolve_ids_by_scheme@127`, `resolve_ids_by_taxonomy@142`, `install_grass_symbols@163`, `main@191`
- `tests/conftest.py`: `_build_fixture_gpkg@27`, `base_session@114`, `osint_env@122`
- `tests/d_osint_test.py`: `test_scheme_search_filters_to_matching_category@10`, `test_taxonomy_filter_matches_multiple_observations@21`, `test_no_filter_imports_everything@32`, `test_combined_scheme_and_taxonomy_filter_is_anded@40`, `test_missing_gpkg_fails_loudly@50`, `test_scheme_without_search_is_rejected@56`, `test_format_symbols_installs_icon_into_gisbase_and_renders@62`, `test_format_symbols_renders_checkpoints_without_error@75`, `test_format_symbols_composites_multiple_categories_in_one_render@86`

## Documentation found in the project

<!-- source: d.osint.html -->

## DESCRIPTION

*d.osint* queries and displays OSINT geographic observations from a local OSINTDB GeoPackage (see the *osintscraper* project's `AI_README.md` for the database's schema and how it's populated). Observations can be searched under any of three vocabularies:

- **OSM** -- the canonical OpenStreetMap tag the observation's category was derived from (e.g. `military=airfield`),
- **NATO** -- an APP-6D-style placement (Symbol Set 20 "Installation", Symbol Set 25 "Control Measure"),
- **UNOCHA** -- a placement within OCHA's published humanitarian icon categories (Energy, Safety & Security, Emergency Telecommunications, ...).

Matching observations are imported into a GRASS vector map with *v.in.ogr*, then either printed as an attribute table (**format=attributes**) or rendered with each category's own icon (**format=symbols**, the default). Icons are converted from SVG to GRASS's native symbol format ahead of time (see *osintscraper*'s `core/svg2grass.py` / the standalone `svg2grasssymbol` tool) and are installed into `$GISBASE/etc/symbol/osint/` the first time they're needed, since GRASS's *d.vect* `icon=` only accepts symbols already present there.

## NOTES

- **scheme** and **search** must be given together (or not at all); omitting both imports/renders every observation matching the group/subgroup/subsubgroup/type filters, if any, or the whole database otherwise.
- **group**/**subgroup**/**subsubgroup**/**type** filter on the canonical (OSM-derived) taxonomy directly and can be combined with **scheme**/**search** (the two filters are ANDed together).
- With **format=symbols**, one *d.vect* call is issued per distinct category present in the result set, so mixed-category results render with the correct icon per point rather than a single icon for everything.
- A category with no registered icon falls back to GRASS's built-in `basic/x` symbol rather than failing the whole render.

## EXAMPLES

Show every military installation as icons on the current display:

<div class="code">

    d.mon start=cairo
    d.osint scheme=NATO search=Installation

</div>

Print the attribute table for every checkpoint/border-control observation, without rendering anything:

<div class="code">

    d.osint group=Military subgroup=Checkpoints format=attributes

</div>

Render only power infrastructure, searching under the humanitarian vocabulary:

<div class="code">

    d.osint scheme=UNOCHA search=Energy size=15

</div>

## SEE ALSO

*[v.in.ogr](v.in.ogr.html), [d.vect](d.vect.html), [v.db.select](v.db.select.html)*

## AUTHORS

Yann Chemin

<!-- source: d.osint.md -->

## DESCRIPTION

*d.osint* queries and displays OSINT geographic observations from a local
OSINTDB GeoPackage (see the *osintscraper* project's `AI_README.md` for
the database's schema and how it's populated). Observations can be
searched under any of three vocabularies:

- **OSM** -- the canonical OpenStreetMap tag the observation's category
  was derived from (e.g. `military=airfield`),
- **NATO** -- an APP-6D-style placement (Symbol Set 20 "Installation",
  Symbol Set 25 "Control Measure"),
- **UNOCHA** -- a placement within OCHA's published humanitarian icon
  categories (Energy, Safety & Security, Emergency Telecommunications,
  ...).

Matching observations are imported into a GRASS vector map with
*v.in.ogr*, then either printed as an attribute table
(**format=attributes**) or rendered with each category's own icon
(**format=symbols**, the default). Icons are converted from SVG to
GRASS's native symbol format ahead of time (see *osintscraper*'s
`core/svg2grass.py` / the standalone `svg2grasssymbol` tool) and are
installed into `$GISBASE/etc/symbol/osint/` the first time they're needed,
since GRASS's `d.vect icon=` only accepts symbols already present there.

## NOTES

- *scheme* and *search* must be given together (or not at all); omitting
  both imports/renders every observation matching the group/subgroup/
  subsubgroup/type filters, if any, or the whole database otherwise.
- *group*/*subgroup*/*subsubgroup*/*type* filter on the canonical
  (OSM-derived) taxonomy directly and can be combined with *scheme*/
  *search* (the two filters are ANDed together).
- With **format=symbols**, one *d.vect* call is issued per distinct
  category present in the result set, so mixed-category results render
  with the correct icon per point rather than a single icon for
  everything.
- A category with no registered icon falls back to GRASS's built-in
  `basic/x` symbol rather than failing the whole render.

## EXAMPLES

Show every military installation as icons on the current display:

```sh
d.mon start=cairo
d.osint scheme=NATO search=Installation
```

Print the attribute table for every checkpoint/border-control observation,
without rendering anything:

```sh
d.osint group=Military subgroup=Checkpoints format=attributes
```

Render only power infrastructure, searching under the humanitarian
vocabulary:

```sh
d.osint scheme=UNOCHA search=Energy size=15
```

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html),
[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html),
[v.db.select](https://grass.osgeo.org/grass-stable/manuals/v.db.select.html)*

## AUTHORS

Yann Chemin

