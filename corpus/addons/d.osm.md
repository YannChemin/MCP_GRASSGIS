# d.osm

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/d.osm`
> **Language**: make, python. Entry point: `d.osm.py`.
> **Status**: local source; not necessarily published online.

Fetch OSM features (military installations, checkpoints, power infrastructure, communications towers) from Overpass for the current region and display them.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| types | string | no | yes |  | Which feature types to query (default: all) |
| output |  | no |  | osm | Name for the imported vector map |
| format | string | no |  | symbols | symbols renders each feature type with its icon; attributes only prints the matching attribute table |
| size | integer | no |  | 20 | Symbol size in format=symbols mode |
| endpoint | string | no |  | https://overpass-api.de/api/interpreter | Overpass API endpoint URL |
| timeout | integer | no |  | 60 | Overpass query timeout in seconds |

## Source map

- `d.osm.py`: `_simple_rule@104`, `_compound_carrier_rule@113`, `_build_overpass_query@3049`, `_fetch_overpass@3061`, `_classify@3073`, `_elements_to_geojson_features@3080`, `install_symbols@3109`, `main@3124`
- `tests/conftest.py`: `fake_overpass_url@56`, `base_session@66`, `osm_env@74`
- `tests/d_osm_test.py`: `test_imports_all_matching_types_by_default@9`, `test_bridge_requires_carrier_tag@19`, `test_tunnel_matches_railway_carrier@29`, `test_types_filter_restricts_results@37`, `test_unmatched_type_filter_yields_empty_map_not_an_error@48`, `test_format_symbols_installs_bundled_symbol_and_composites@58`

## Documentation found in the project

<!-- source: d.osm.html -->

## DESCRIPTION

*d.osm* fetches OSINT-relevant OpenStreetMap features -- military installations, checkpoints, power infrastructure, communications towers, and transportation chokepoints -- live from the public [Overpass API](https://overpass-api.de/) for the **current GRASS computational region**, and displays them with pre-baked GRASS symbols shipped with this addon. Seventeen feature types are recognized:

| type                 | OSM tag                                     |
|----------------------|---------------------------------------------|
| military_airfield    | `military=airfield`                         |
| military_base        | `military=base`                             |
| bunker               | `military=bunker`                           |
| naval_base           | `military=naval_base`                       |
| training_area        | `military=training_area`                    |
| checkpoint           | `barrier=checkpoint`                        |
| border_control       | `amenity=border_control`                    |
| power_plant          | `power=plant`                               |
| substation           | `power=substation`                          |
| communications_tower | `man_made=communications_tower`             |
| civilian_airport     | `aeroway=aerodrome`                         |
| port_harbour         | `harbour=yes`                               |
| ferry_terminal       | `amenity=ferry_terminal`                    |
| railway_station      | `railway=station`                           |
| toll_booth           | `barrier=toll_booth`                        |
| bridge               | `bridge=yes` + (`highway=*` or `railway=*`) |
| tunnel               | `tunnel=yes` + (`highway=*` or `railway=*`) |

**bridge** and **tunnel** are the two exceptions to "one OSM tag per type": in OSM these are modifier tags on a road/rail way, not a standalone tag=value pair, so matching requires both the modifier tag *and* a carrier tag (`highway` or `railway`, any value) on the same element -- `bridge=yes` alone (e.g. on a building) does not match. Unlike the *d.osint* addon, *d.osm* has **no local database** -- every run queries Overpass live for whatever region is currently set with *g.region* (reprojected to lat/lon automatically, regardless of the current project's CRS), and nothing is cached between runs. It also has **no dependency on any other project's code**: only the Python standard library and `grass.script` are used, and all 17 GRASS symbol files are embedded as static text generated once, ahead of time -- there is no live SVG-to-symbol conversion step at runtime.

## NOTES

- Query results depend entirely on how thoroughly the current region has been mapped in OpenStreetMap -- absence of a symbol on the map is not evidence of absence in reality.
- Be considerate of the shared public Overpass endpoint: avoid very large regions or tight repeated polling. Use **endpoint=** to point at a different Overpass mirror or a self-hosted instance if you need heavier use.
- With **format=symbols**, one *d.vect* call is issued per distinct feature type present in the result set, so mixed-type results render with the correct icon per point.
- If Overpass returns nothing for the current region, an empty vector map is still created (so subsequent commands referencing **output=** don't fail), and a warning is printed rather than treating "found nothing" as an error.

## EXAMPLES

Show every recognized feature type in the current region:

<div class="code">

    g.region region=my_area_of_interest
    d.mon start=cairo
    d.osm

</div>

Only checkpoints and border crossings, as an attribute table:

<div class="code">

    d.osm types=checkpoint,border_control format=attributes

</div>

Query against a self-hosted Overpass instance:

<div class="code">

    d.osm endpoint=http://localhost:12345/api/interpreter

</div>

## SEE ALSO

*[v.in.ogr](v.in.ogr.html), [d.vect](d.vect.html), [g.region](g.region.html)* The private *d.osint* addon is a related, database-backed companion to this tool, built for a specific local OSINTDB rather than live queries.

## AUTHORS

Yann Chemin

<!-- source: d.osm.md -->

## DESCRIPTION

*d.osm* fetches OSINT-relevant OpenStreetMap features -- military
installations, checkpoints, power infrastructure, communications towers,
and transportation chokepoints -- live from the public
[Overpass API](https://overpass-api.de/) for the *current GRASS
computational region*, and displays them with pre-baked GRASS symbols
shipped with this addon.

Seventeen feature types are recognized:

| type                    | OSM tag                                        |
|-------------------------|-------------------------------------------------|
| military_airfield       | `military=airfield`                             |
| military_base           | `military=base`                                 |
| bunker                  | `military=bunker`                               |
| naval_base               | `military=naval_base`                          |
| training_area            | `military=training_area`                       |
| checkpoint               | `barrier=checkpoint`                           |
| border_control            | `amenity=border_control`                      |
| power_plant               | `power=plant`                                  |
| substation                 | `power=substation`                            |
| communications_tower        | `man_made=communications_tower`             |
| civilian_airport            | `aeroway=aerodrome`                           |
| port_harbour                 | `harbour=yes`                                |
| ferry_terminal                | `amenity=ferry_terminal`                    |
| railway_station                | `railway=station`                          |
| toll_booth                      | `barrier=toll_booth`                      |
| bridge                            | `bridge=yes` + (`highway=*` or `railway=*`) |
| tunnel                              | `tunnel=yes` + (`highway=*` or `railway=*`) |

`bridge` and `tunnel` are the two exceptions to "one OSM tag per type":
in OSM these are modifier tags on a road/rail way, not a standalone
tag=value pair, so matching requires both the modifier tag *and* a
carrier tag (`highway` or `railway`, any value) on the same element --
`bridge=yes` alone (e.g. on a building) does not match.

Unlike the *d.osint* addon, *d.osm* has **no local database** -- every run
queries Overpass live for whatever region is currently set with
*g.region* (reprojected to lat/lon automatically, regardless of the
current project's CRS), and nothing is cached between runs. It also has
**no dependency on any other project's code**: only the Python standard
library and `grass.script` are used, and all 17 GRASS symbol files are
embedded as static text generated once, ahead of time -- there is no
live SVG-to-symbol conversion step at runtime.

## NOTES

- Query results depend entirely on how thoroughly the current region has
  been mapped in OpenStreetMap -- absence of a symbol on the map is not
  evidence of absence in reality.
- Be considerate of the shared public Overpass endpoint: avoid very large
  regions or tight repeated polling. Use *endpoint=* to point at a
  different Overpass mirror or a self-hosted instance if you need heavier
  use.
- With **format=symbols**, one *d.vect* call is issued per distinct
  feature type present in the result set, so mixed-type results render
  with the correct icon per point.
- If Overpass returns nothing for the current region, an empty vector map
  is still created (so subsequent commands referencing *output=* don't
  fail), and a warning is printed rather than treating "found nothing" as
  an error.

## EXAMPLES

Show every recognized feature type in the current region:

```sh
g.region region=my_area_of_interest
d.mon start=cairo
d.osm
```

Only checkpoints and border crossings, as an attribute table:

```sh
d.osm types=checkpoint,border_control format=attributes
```

Query against a self-hosted Overpass instance:

```sh
d.osm endpoint=http://localhost:12345/api/interpreter
```

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html),
[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html),
[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html)*

The private *d.osint* addon is a related, database-backed companion to
this tool, built for a specific local OSINTDB rather than live queries.

## AUTHORS

Yann Chemin

