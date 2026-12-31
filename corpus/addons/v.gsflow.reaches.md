# v.gsflow.reaches

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.reaches`
> **Language**: make, python. Entry point: `v.gsflow.reaches.py`.
> **Status**: local source; not necessarily published online.

Build stream "reaches" that link PRMS segments to MODFLOW cells

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| segment_input |  | yes |  |  | PRMS stream segments |
| grid_input |  | yes |  |  | MODFLOW grid |
| elevation |  | yes |  |  | DEM for slope along reaches |
| output |  | yes |  |  | Reaches for GSFLOW |
| s_min | double | no |  | 0.0001 | Minimum reach slope |
| h_stream | double | no |  | 1 | Stream channel depth (bank height) [m] |
| upstream_easting_column_seg | string | no |  | x1 | Upstream easting (or x or lon) column name |
| upstream_northing_column_seg | string | no |  | y1 | Upstream northing (or y or lat) column name |
| downstream_easting_column_seg | string | no |  | x2 | Downstream easting (or x or lon) column name |
| downstream_northing_column_seg | string | no |  | y2 | Downstream northing (or y or lat) column name |
| tostream_cat_column_seg | string | no |  | tostream | Adjacent downstream segment cat (0 = offmap) |
| strthick | double | no |  | 1 | Streambed sediment thickness [m] |
| strhc1 | double | no |  | 5 | Streambed hydraulic conductivity [m/day] |
| thts | double | no |  | 0.35 | theta_sat: Streambed saturated water content (i.e. porosity) [unitless] |
| thti | double | no |  | 0.3 | Streambed initial water content [unitless] |
| eps | double | no |  | 3.5 | Epsilon: streambed Brooks-Corey exponent [unitless] |
| uhc | double | no |  | 0.3 | Streambed unsaturated zone saturated hydraulic conductivity [m/day] |

## Source map

- `v.gsflow.reaches.py`: `main@191`

## Documentation found in the project

<!-- source: v.gsflow.reaches.html -->

## DESCRIPTION

*v.gsflow.reaches* produces channel "reaches", which are the intersection between PRMS stream segments and MODFLOW grid cells, for the USGS combined groundwater and surface-water model GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.segments](v.gsflow.segments), [v.gsflow.mapdata](v.gsflow.mapdata), [v.stream.inbasin](v.stream.inbasin), [v.stream.network](v.stream.network)

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.reaches.md -->

## DESCRIPTION

*v.gsflow.reaches* produces channel "reaches", which are the
intersection between PRMS stream segments and MODFLOW grid cells, for
the USGS combined groundwater and surface-water model GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
vegetation in the hydrological response of tropical glaciated watersheds
to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San
Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export),
[v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid),
[v.gsflow.hruparams](v.gsflow.hruparams),
[v.gsflow.segments](v.gsflow.segments),
[v.gsflow.mapdata](v.gsflow.mapdata),
[v.stream.inbasin](v.stream.inbasin),
[v.stream.network](v.stream.network)

## AUTHOR

Andrew D. Wickert

