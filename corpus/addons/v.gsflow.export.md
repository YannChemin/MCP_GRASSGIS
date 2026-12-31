# v.gsflow.export

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.export`
> **Language**: make, python. Entry point: `v.gsflow.export.py`.
> **Status**: local source; not necessarily published online.

Export databse tables and pour point for GSFLOW input and control files

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| reaches_input |  | no |  |  | Reaches where stream segments overlap MODFLOW grid cells |
| segments_input |  | no |  |  | Stream segments, coincident with HRUs |
| gravres_input |  | no |  |  | Union of MODFLOW grid and HRUs |
| hru_input |  | no |  |  | PRMS-style hydrologic response units |
| pour_point_input |  | no |  |  | Pour point at the outlet of the basin |
| bc_cell_input |  | no |  |  | Boundary condition cell downstream of pour point |
| reaches_output |  | no |  |  | Reaches table, no file ext |
| segments_output |  | no |  |  | Segments table, no file ext |
| gravres_output |  | no |  |  | Gravity Reservoir output table for GSFLOW input, no file ext |
| hru_output |  | no |  |  | HRU table, no file ext |
| pour_point_boundary_output |  | no |  |  | Pour point and b.c. coordinates for GSFLOW input, no file ext |

## Source map

- `v.gsflow.export.py`: `get_columns_in_order@134`, `main@148`

## Documentation found in the project

<!-- source: v.gsflow.export.html -->

## DESCRIPTION

*v.gsflow.export* produces output tables and maps that are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW. These are read in through a sequence of ["GSFLOW pre-processor" scripts available at the University of Minnesota's Hydro GitHub page](https://github.com/UMN-Hydro/GSFLOW_pre-processor).

## NOTES

These outputs comprise many ASCII files that are read in by GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

*[v.gsflow.gravres](v.gsflow.gravres.html), [v.gsflow.grid](v.gsflow.grid.html), [v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)*

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.export.md -->

## DESCRIPTION

*v.gsflow.export* produces output tables and maps that are used for the
USGS combined groundwater (MODFLOW) and surface-water (PRMS) model
GSFLOW. These are read in through a sequence of ["GSFLOW pre-processor"
scripts available at the University of Minnesota's Hydro GitHub
page](https://github.com/UMN-Hydro/GSFLOW_pre-processor).

## NOTES

These outputs comprise many ASCII files that are read in by GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
vegetation in the hydrological response of tropical glaciated watersheds
to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San
Francisco, CA.

## SEE ALSO

*[v.gsflow.gravres](v.gsflow.gravres.md),
[v.gsflow.grid](v.gsflow.grid.md),
[v.gsflow.hruparams](v.gsflow.hruparams.md),
[v.gsflow.reaches](v.gsflow.reaches.md),
[v.gsflow.segments](v.gsflow.segments.md),
[v.gsflow.mapdata](v.gsflow.mapdata.md),
[v.stream.inbasin](v.stream.inbasin.md),
[v.stream.network](v.stream.network.md)*

## AUTHOR

Andrew D. Wickert

