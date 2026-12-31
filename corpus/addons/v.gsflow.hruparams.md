# v.gsflow.hruparams

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.hruparams`
> **Language**: make, python. Entry point: `v.gsflow.hruparams.py`.
> **Status**: local source; not necessarily published online.

Set parameters for GSFLOW Hydrologic Response Units (HRUs)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation |  | yes |  |  | Elevation raster |
| cov_type |  | no |  | 0 | land cover: rast or int: 0=bare soil; 1=grass; 2=shrub; 3=tree; 4=conif |
| soil_type |  | no |  | 2 | soil: rast or int: 1=sand; 2=loam; 3=clay |
| input |  | yes |  |  | Sub-basins to become HRUs |
| output |  | yes |  |  | HRUs |
| slope | string | yes |  |  | Slope [unitless]: r.slope.aspect format=percent zscale=0.01 |
| aspect | string | yes |  |  | Aspect from r.slope.aspect |

## Source map

- `v.gsflow.hruparams.py`: `create_iterator@109`, `main@120`

## Documentation found in the project

<!-- source: v.gsflow.hruparams.html -->

## DESCRIPTION

*v.gsflow.hruparameters* uploads required parameters to run the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW to each of the hydrologic response units (HRU) in the study watershed.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export.html), [v.gsflow.gravres](v.gsflow.gravres.html), [v.gsflow.grid](v.gsflow.grid.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.hruparams.md -->

## DESCRIPTION

*v.gsflow.hruparameters* uploads required parameters to run the USGS
combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW to
each of the hydrologic response units (HRU) in the study watershed.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
vegetation in the hydrological response of tropical glaciated watersheds
to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San
Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export.md),
[v.gsflow.gravres](v.gsflow.gravres.md),
[v.gsflow.grid](v.gsflow.grid.md),
[v.gsflow.reaches](v.gsflow.reaches.md),
[v.gsflow.segments](v.gsflow.segments.md),
[v.gsflow.mapdata](v.gsflow.mapdata.md),
[v.stream.inbasin](v.stream.inbasin.md),
[v.stream.network](v.stream.network.md)

## AUTHOR

Andrew D. Wickert

