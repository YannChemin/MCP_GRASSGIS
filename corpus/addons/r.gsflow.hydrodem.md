# r.gsflow.hydrodem

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.gsflow.hydrodem`
> **Language**: make, python. Entry point: `r.gsflow.hydrodem.py`.
> **Status**: local source; not necessarily published online.

Creates hydrologically correct MODFLOW DEM from higher-res DEM

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input higher-resolution elevation data |
| grid |  | yes |  |  | MODFLOW grid |
| streams |  | yes |  |  | Vector map of stream network (lines) |
| streams_modflow |  | yes |  |  | Stream network at MODFLOW grid resolution |
| dem_modflow |  | no |  |  | Hydrologically corrected DEM at MODFLOW grid resolution |

## Source map

- `r.gsflow.hydrodem.py`: `main@88`

## Documentation found in the project

<!-- source: r.gsflow.hydrodem.html -->

## DESCRIPTION

*r.gsflow.hydrodem* generates a hydrologically-correct MODFLOW DEM for GSFLOW based on higher-resolution flow routing. It does so by taking minimum grid cell elevations where streams are present, and mean grid cell elevations elsewhere, while coarsening the resolution to that of the specified MODFLOW grid resolution.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.reaches](v.gsflow.reaches), [v.gsflow.segments](v.gsflow.segments), [v.gsflow.mapdata](v.gsflow.mapdata), [v.stream.inbasin](v.stream.inbasin), [v.stream.network](v.stream.network)

## AUTHOR

Andrew D. Wickert

<!-- source: r.gsflow.hydrodem.md -->

## DESCRIPTION

*r.gsflow.hydrodem* generates a hydrologically-correct MODFLOW DEM for
GSFLOW based on higher-resolution flow routing. It does so by taking
minimum grid cell elevations where streams are present, and mean grid
cell elevations elsewhere, while coarsening the resolution to that of
the specified MODFLOW grid resolution.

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
[v.gsflow.reaches](v.gsflow.reaches),
[v.gsflow.segments](v.gsflow.segments),
[v.gsflow.mapdata](v.gsflow.mapdata),
[v.stream.inbasin](v.stream.inbasin),
[v.stream.network](v.stream.network)

## AUTHOR

Andrew D. Wickert

