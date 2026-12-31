# v.gsflow.mapdata

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.mapdata`
> **Language**: make, python. Entry point: `v.gsflow.mapdata.py`.
> **Status**: local source; not necessarily published online.

Upload data to PRMS data

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| map |  | yes |  |  | GSFLOW vect: HRUs, MODFLOW grid, gravres, segments, or reaches |
| vector_area |  | no |  |  | Input vector area (polygon) data set (e.g., geologic map) |
| vector_points |  | no |  |  | Input vector points data set (e.g., field surveys at points) |
| raster |  | no |  |  | Input raster gridded data set (e.g., gridded soils data) |
| dxy | string | no |  | 100 | Cell size for rasterization of vector_area, if needed |
| column | string | no |  |  | Column to which to upload data (will create if doesn't exist) |
| from_column | string | no |  |  | Column from which to upload data (for vector input) |
| attrtype | string | no |  |  | Data type in column; user may treat int as float |

## Source map

- `v.gsflow.mapdata.py`: `main@123`

## Documentation found in the project

<!-- source: v.gsflow.mapdata.html -->

## DESCRIPTION

*v.gsflow.mapdata* allows the user to add attributes from any raster or vector (area or point) data set to a GSFLOW set of HRUs, MODFLOW grid cells, gravity reservoirs, stream segments, or stream reaches. It does so by using either an averaging or a nearest-neighbor approach, depending on the type of both the data source geometry (raster, vector area, vector point) and, if it is a vector, the data source in the column (integer, string (varchar), or float (double precision)).  
Nearest-neighbor ([v.distance](https://grass.osgeo.org/grass-stable/manuals/v.distance.html),) is used for:  
Vector point data  
Vector area data in which the data type in the column that is queried is integer or varchar  
An average ([v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html),) is used for:  
Raster data  
Vector area data with data in the column that is queried that is of "double precision" type  

## SEE ALSO

*[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [r.gsflow.hydrodem](r.gsflow.hydrodem.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)*

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.mapdata.md -->

## DESCRIPTION

*v.gsflow.mapdata* allows the user to add attributes from any raster or
vector (area or point) data set to a GSFLOW set of HRUs, MODFLOW grid
cells, gravity reservoirs, stream segments, or stream reaches. It does
so by using either an averaging or a nearest-neighbor approach,
depending on the type of both the data source geometry (raster, vector
area, vector point) and, if it is a vector, the data source in the
column (integer, string (varchar), or float (double precision)).  
Nearest-neighbor
([v.distance](https://grass.osgeo.org/grass-stable/manuals/v.distance.html),)
is used for:  
Vector point data  
Vector area data in which the data type in the column that is queried is
integer or varchar  
An average
([v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html),)
is used for:  
Raster data  
Vector area data with data in the column that is queried that is of
"double precision" type  

## SEE ALSO

*[v.gsflow.export](v.gsflow.export),
[v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid),
[v.gsflow.hruparams](v.gsflow.hruparams.md),
[v.gsflow.reaches](v.gsflow.reaches.md),
[v.gsflow.segments](v.gsflow.segments.md),
[r.gsflow.hydrodem](r.gsflow.hydrodem.md),
[v.stream.inbasin](v.stream.inbasin.md),
[v.stream.network](v.stream.network.md)*

## AUTHOR

Andrew D. Wickert

