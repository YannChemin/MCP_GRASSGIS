<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.osm*** - Imports OpenStreetMap data into GRASS GIS.

## KEYWORDS

[osm](osm.html), [vector](topic_vector.html), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**v.in.osm**  

</div>

**v.in.osm --help**  

<div id="synopsis">

**v.in.osm** \[-**ol**\] **input**=*name* \[**output**=*name*\] \[**where**=*sql_query*\] \[**type**=*string*\[,*string*,...\]\] \[**table**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Override projection check (use current project's projection)

Assume that the dataset has the same projection as the current project; without this flag the data are reprojected to the current project's CRS

**-l**  
List available OGR layers in data source and exit

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**input**=*name* **\[required\]**  
Table file to be imported or DB connection string

**output**=*name*  
Name for output vector map

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**type**=*string\[,*string*,...\]*  
Name for output vector map

Options: *point, line, boundary, centroid*

Default: *point,line,boundary,centroid*

**table**=*name*  
Name of attribute table

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.osm* imports OpenStreetMap data.

The feature types follow the geometry of the selected **table** (OGR layer): polygon layers (e.g. `multipolygons` of an OSM/PBF file or `planet_osm_polygon` of an osm2pgsql database) are imported as areas (boundaries and centroids, with their attributes), point and line layers as points and lines. Types given in **type** that do not match the layer geometry are ignored.

By default the selected features (after the **where** filter) are reprojected to the coordinate reference system of the current project. With the **-o** flag the data are imported without reprojection, assuming they are already in the project's CRS.

## <span id="notes">NOTES</span>

Line layers are split at every vertex and rebuilt into polylines (*v.split*, *v.build.polylines*); polygon layers are imported directly with *v.in.ogr* so that multipolygon rings form areas.

Reprojection is done with GDAL (a temporary GeoPackage in the project CRS) before the import.

## <span id="examples">EXAMPLES</span>

Import from PostgreSQL DB:

<div class="code">

    v.in.osm input="PG:host=localhost dbname=gis user=ostepok" table=planet_osm_line \
             type=point,line output=roads where="highway is not null"

</div>

Import from OSM PBF file:

<div class="code">

    v.in.osm input=saarland-latest.osm.pbf table=lines type=point,line output=roads \
             where="highway is not null"

</div>

Import OSM buildings and land use as areas into a projected project:

<div class="code">

    v.in.osm input=saarland-latest.osm.pbf table=multipolygons output=buildings \
             where="building IS NOT NULL"
    v.in.osm input=saarland-latest.osm.pbf table=multipolygons output=landuse \
             where="landuse IS NOT NULL OR \"natural\" IS NOT NULL"

</div>

## <span id="requirements">REQUIREMENTS</span>

GDAL Python bindings (OSM driver). For database input: PostgreSQL, PostGIS, [osm2pgsql](https://wiki.openstreetmap.org/wiki/Osm2pgsql)

## <span id="see-also">SEE ALSO</span>

*[v.build.polylines](https://grass.osgeo.org/grass-stable/manuals/v.build.polylines.html), [v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## <span id="authors">AUTHORS</span>

Stepan Turek

## SOURCE CODE

Available at: [v.in.osm source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.osm) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.osm))

Latest change: Wednesday Sep 30 01:58:33 2026 in commit: 9e5fa5e1d0c613111080aa9f6a42fcbf01b30a4f

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
