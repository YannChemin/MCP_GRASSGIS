# v.gsflow.grid

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.grid`
> **Language**: make, python. Entry point: `v.gsflow.grid.py`.
> **Status**: local source; not necessarily published online.

Builds grid for the MODFLOW component of GSFLOW

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| basin |  | yes |  |  | Study basin, over which to build a MODFLOW grid |
| pour_point |  | yes |  |  | Pour point, to which row and col (MODFLOW) will be added |
| raster_input |  | no |  |  | Raster to be resampled to grid resolution |
| dx |  | yes |  |  | Cell size suggestion (x / E / zonal), map units: rounds to DEM |
| dy |  | yes |  |  | Cell size suggestion (y / N / meridional), map units: rounds to DEM |
| output |  | yes |  |  | MODFLOW grid |
| mask_output |  | no |  |  | Raster basin mask: inside (1) or outside (0) the watershed? |
| bc_cell |  | yes |  |  | Constant-head boundary condition cell |

## Source map

- `v.gsflow.grid.py`: `main@105`

## Documentation found in the project

<!-- source: v.gsflow.grid.html -->

## DESCRIPTION

*v.gsflow.grid* generates the MODFLOW grid and associated basin mask that are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [r.gsflow.hydrodem](r.gsflow.hydrodem.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.grid.md -->

## DESCRIPTION

*v.gsflow.grid* generates the MODFLOW grid and associated basin mask
that are used for the USGS combined groundwater (MODFLOW) and
surface-water (PRMS) model GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
vegetation in the hydrological response of tropical glaciated watersheds
to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San
Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export),
[v.gsflow.gravres](v.gsflow.gravres),
[v.gsflow.hruparams](v.gsflow.hruparams),
[v.gsflow.reaches](v.gsflow.reaches.md),
[v.gsflow.segments](v.gsflow.segments.md),
[v.gsflow.mapdata](v.gsflow.mapdata.md),
[r.gsflow.hydrodem](r.gsflow.hydrodem.md),
[v.stream.inbasin](v.stream.inbasin.md),
[v.stream.network](v.stream.network.md)

## AUTHOR

Andrew D. Wickert

