# v.clean.ogr

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.clean.ogr`
> **Language**: make, python. Entry point: `v.clean.ogr.py`.
> **Status**: local source; not necessarily published online.

Imports vector data into a GRASS vector map, cleans the data topologically, and exports them again using OGR library.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List available OGR layers in data source and exit
- `-u` Open an existing output OGR datasource for update
- `-f` List supported output formats and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | Example: directory containing shapefiles |
| layer | string | yes | no |  | Examples: shapefile name without .shp |
| sql_query | string | no | no |  | Example: income < 1000 and population >= 10000 |
| encoding | string | no | no |  | Overrides encoding interpretation, useful when importing ESRI Shapefile |
| key | string | no | no |  | If not given, categories are generated as unique values and stored in 'cat' column |
| name | string | no | no |  | If not given, all geometry columns from the input are used |
| snap | double | no | no | -1 | '-1' for no snap |
| min_area | double | no | no | 0 | Disabled with values <= 0 |
| name | string | yes | no |  | Examples: filename for a GeoPackage, directory for shapefiles |
| format | string | yes | no | GPKG | Data format to write |

## Source map

- `v.clean.ogr.py`: `cleanup@170`, `main@178`

## Documentation found in the project

<!-- source: v.clean.ogr.html -->

## DESCRIPTION

*v.clean.ogr* cleans non-topological polygons in an OGR datasource by importing, cleaning, and exporting these polgons. This module should not be used with polygons that are correctly overlapping, e.g. buffers.

*v.clean.ogr* imports vector data from files and database connections supported by the [OGR](https://gdal.org/) library into a temporary location. Only one input layer is imported.

Polygons in the input layer are automatically cleaned during impport. More thorough cleaning can be achieved by using the **snap** and **min_area** options.

The cleaned result is exported to the selected **output** datasource with "\_clean" appended to the input layer name. Any overlaps are exported with "\_overlaps" appended to the input layer name.

### Supported Vector Formats

*v.clean.ogr* uses the OGR library which supports various vector data formats including [GeoPackage](https://gdal.org/drivers/vector/gpkg.html), [ESRI Shapefile](https://gdal.org/drivers/vector/shapefile.html), [Mapinfo File](https://gdal.org/drivers/vector/mitab.html), UK .NTF, SDTS, TIGER, IHO S-57 (ENC), DGN, GML, GPX, AVCBin, REC, Memory, OGDI, and PostgreSQL, depending on the local OGR installation. For details see the [OGR web site](https://gdal.org/drivers/vector/index.html). The OGR (Simple Features Library) is part of the [GDAL](https://gdal.org) library, hence GDAL needs to be installed to use *v.clean.ogr*.

The list of actually supported formats can be printed by **-f** flag.

## NOTES

### Topology cleaning

When importing polygons, non-topological polygons are converted to topological areas. If the input polygons contain errors (unexpected overlapping areas, small gaps between polygons, or warnings about being unable to calculate centroids), the import might need to be repeated using a *snap* value as suggested in the output messages.

The *snap* threshold defines the maximal distance from one to another vertex in map units (for latitude-longitude locations in degree). If there is no other vertex within *snap* distance, no snapping will be done. Note that a too large value can severely damage area topology, beyond repair.

Further cleaning can be achieved by removing small areas using the **min_area** option. Note that units are always squaremeters. Values for **min_area** should generally be small, a value of 0.5 can already clean up lots of artefacts.

## EXAMPLE

Cleaning polygons in a Shapefile in the current directory *research_area*

<div class="code">

    v.clean.ogr input=research_area layer=research_area output=research_area \
                snap=1e-4 min_area=1 -u --overwrite

</div>

Two new Shapefile layers "research_area_clean" and "research_area_overlaps" may be created in the same directory.

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html), [v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html), [v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html)*

## AUTHOR

Markus Metz

<!-- source: v.clean.ogr.md -->

## DESCRIPTION

*v.clean.ogr* cleans non-topological polygons in an OGR datasource by
importing, cleaning, and exporting these polgons. This module should not
be used with polygons that are correctly overlapping, e.g. buffers.

*v.clean.ogr* imports vector data from files and database connections
supported by the [OGR](https://gdal.org/) library into a temporary
location. Only one input layer is imported.

Polygons in the input layer are automatically cleaned during impport.
More thorough cleaning can be achieved by using the **snap** and
**min\_area** options.

The cleaned result is exported to the selected **output** datasource
with "\_clean" appended to the input layer name. Any overlaps are
exported with "\_overlaps" appended to the input layer name.

### Supported Vector Formats

*v.clean.ogr* uses the OGR library which supports various vector data
formats including
[GeoPackage](https://gdal.org/drivers/vector/gpkg.html), [ESRI
Shapefile](https://gdal.org/drivers/vector/shapefile.html), [Mapinfo
File](https://gdal.org/drivers/vector/mitab.html), UK .NTF, SDTS, TIGER,
IHO S-57 (ENC), DGN, GML, GPX, AVCBin, REC, Memory, OGDI, and
PostgreSQL, depending on the local OGR installation. For details see the
[OGR web site](https://gdal.org/drivers/vector/index.html). The OGR
(Simple Features Library) is part of the [GDAL](https://gdal.org)
library, hence GDAL needs to be installed to use *v.clean.ogr*.

The list of actually supported formats can be printed by **-f** flag.

## NOTES

### Topology cleaning

When importing polygons, non-topological polygons are converted to
topological areas. If the input polygons contain errors (unexpected
overlapping areas, small gaps between polygons, or warnings about being
unable to calculate centroids), the import might need to be repeated
using a *snap* value as suggested in the output messages.

The *snap* threshold defines the maximal distance from one to another
vertex in map units (for latitude-longitude locations in degree). If
there is no other vertex within *snap* distance, no snapping will be
done. Note that a too large value can severely damage area topology,
beyond repair.

Further cleaning can be achieved by removing small areas using the
**min\_area** option. Note that units are always squaremeters. Values
for **min\_area** should generally be small, a value of 0.5 can already
clean up lots of artefacts.

## EXAMPLE

Cleaning polygons in a Shapefile in the current directory
*research\_area*

```sh
v.clean.ogr input=research_area layer=research_area output=research_area \
            snap=1e-4 min_area=1 -u --overwrite
```

Two new Shapefile layers "research\_area\_clean" and
"research\_area\_overlaps" may be created in the same directory.

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html),
[v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html),
[v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html)*

## AUTHOR

Markus Metz

