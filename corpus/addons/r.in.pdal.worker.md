# r.in.pdal.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/r.in.pdal.worker`
> **Language**: make, python. Entry point: `r.in.pdal.worker.py`.
> **Status**: local source; not necessarily published online.

Worker GRASS GIS addon for r.in.pdal.

## Interface (from parser directives / C definitions)

Flags:

- `-w` Reprojects input dataset to the coordinate system of the GRASS location (by default only datasets with the matching coordinate system can be imported
- `-e` Set internally computational region extents based on the point cloud
- `-n` Set computation region to match the 2D extent and resolution of the newly created new raster map
- `-o` Assume that the dataset has same projection as the current location
- `-d` For getting values from base raster, use its actual resolution instead of computational region resolution
- `-p` Print LAS file info and exit
- `-g` Print data file extent in shell script style and then exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| new_mapset | string | no | no |  | Name of new mapset where to compute the building MASK |
| res | double | yes | no |  | Resolution which is set with g.region before r.in.pdal |
| name | string | no | no |  | LiDAR input files in LAS format (*.las or *.laz) |
| name | string | no | no |  | Name for output raster map |
| name | string | no | no |  | LiDAR input files in LAS format (*.las or *.laz) |
| method | string | no | no | mean | Statistic to use for raster values |
| type | string | no | no | FCELL | Storage type for resultant raster map |
| name | string | no | no |  | The scale for Z is applied beforehand, the range filter for Z afterwards |
| min,max | double | no | no |  | Applied after base_raster transformation step |
| zscale | double | no | no | 1.0 | Scale to apply to Z data |
| min,max | double | no | no |  | Filter range for intensity values (min,max) |
| iscale | double | no | no | 1.0 | Scale to apply to intensity values |
| min,max | double | no | no |  | Filter range for output dimension values (min,max) |
| dscale | double | no | no |  | Use if output dimension is not Z or intensity |
| input_srs | string | no | no |  | Override input dataset coordinate system using EPSG code or WKT definition |
| pth | integer | no | no |  | pth percentile of the values |
| trim | double | no | no |  | Discard <trim> percent of the smallest and <trim> percent of the largest observations |
| resolution | double | no | no |  | Output raster resolution |
| return_filter | string | no | no |  | If not specified, all points are imported |
| class_filter | integer | no | yes |  | Input is comma separated integers. If not specified, all points are imported. |
| dimension | string | no | no | z | Dimension (variable) to use for raster values |
| user_dimension | string | no | no |  | PDAL dimension name |

## Source map

- `r.in.pdal.worker.py`: `reset_region@319`, `cleanup@332`, `switch_to_new_mapset@338`, `main@376`

## Documentation found in the project

<!-- source: r.in.pdal.worker.html -->

## DESCRIPTION

*r.in.pdal.worker* worker addon for *r.in.pdal*.

## SEE ALSO

*[r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html)*

## AUTHOR

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.in.pdal.worker.md -->

## DESCRIPTION

*r.in.pdal.worker* worker addon for *r.in.pdal*.

## SEE ALSO

*[r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html)*

## AUTHOR

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

