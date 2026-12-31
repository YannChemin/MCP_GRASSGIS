# v.gsflow.gravres

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.gravres`
> **Language**: make, python. Entry point: `v.gsflow.gravres.py`.
> **Status**: local source; not necessarily published online.

Set parameters for GSFLOW Hydrologic Response Units (HRUs)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| hru_input |  | yes |  |  | Sub-basins |
| grid_input |  | yes |  |  | MODFLOW grid |
| output |  | yes |  |  | Gravity reservoirs: union (AND) of sub-basins and MODFLOW grid |

## Source map

- `v.gsflow.gravres.py`: `main@79`

## Documentation found in the project

<!-- source: v.gsflow.gravres.html -->

## DESCRIPTION

*v.gsflow.gravres* produces "gravity reservoirs" that are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW. Each "gravity reservoir" is the union between a hydrologic response unit (HRU) and part or all of a co-located MODFLOW grid cell. These link surface-water and groundwater flow.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

*[v.gsflow.export](v.gsflow.export), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.reaches](v.gsflow.reaches), [v.gsflow.segments](v.gsflow.segments), [v.gsflow.mapdata](v.gsflow.mapdata), [v.stream.inbasin](v.stream.inbasin), [v.stream.network](v.stream.network)*

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.gravres.md -->

## DESCRIPTION

*v.gsflow.gravres* produces "gravity reservoirs" that are used for the
USGS combined groundwater (MODFLOW) and surface-water (PRMS) model
GSFLOW. Each "gravity reservoir" is the union between a hydrologic
response unit (HRU) and part or all of a co-located MODFLOW grid cell.
These link surface-water and groundwater flow.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
vegetation in the hydrological response of tropical glaciated watersheds
to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San
Francisco, CA.

## SEE ALSO

*[v.gsflow.export](v.gsflow.export), [v.gsflow.grid](v.gsflow.grid),
[v.gsflow.hruparams](v.gsflow.hruparams),
[v.gsflow.reaches](v.gsflow.reaches),
[v.gsflow.segments](v.gsflow.segments),
[v.gsflow.mapdata](v.gsflow.mapdata),
[v.stream.inbasin](v.stream.inbasin),
[v.stream.network](v.stream.network)*

## AUTHOR

Andrew D. Wickert

