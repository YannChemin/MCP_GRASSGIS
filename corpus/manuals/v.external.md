<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.external*** - Creates a new pseudo-vector map as a link to an OGR-supported layer or a PostGIS feature table.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [external](keywords.html#external), [OGR](keywords.html#OGR), [PostGIS](keywords.html#PostGIS), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**v.external**  

</div>

**v.external --help**  

<div id="synopsis">

**v.external** \[-**ojfltb**\] **input**=*string* \[**layer**=*name*\] \[**where**=*sql_query*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Override projection check (use current project's CRS)

Assume that the dataset has the same coordinate reference system as the current project

**-j**  
Perform projection check only and exit

**-f**  
List supported formats and exit

**-l**  
List available layers in data source and exit

**-t**  
List available layers including feature type in data source and exit

Format: layer name,type,projection check,geometry

**-b**  
Do not build topology

Advantageous when handling a large number of points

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

**input**=*string* **\[required\]**  
Name of input OGR or PostGIS data source

Examples:  
        ESRI Shapefile: directory containing a shapefile  
        MapInfo File: directory containing a mapinfo file  
        PostGIS database: connection string, eg. 'PG:dbname=db user=grass'

**layer**=*name*  
Name of OGR layer or PostGIS feature table to be linked

Examples:  
        ESRI Shapefile: shapefile name  
        MapInfo File: mapinfo file name  
        PostGIS database: table name

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*name*  
Name for output GRASS vector map (default: input layer)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#supported-ogr-vector-formats" class="toc">Supported OGR vector formats</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#esri-shapefile" class="toc">ESRI Shapefile</a>
  - <a href="#postgis-layers" class="toc">PostGIS layers</a>
  - <a href="#mapinfo-files" class="toc">MapInfo files</a>
  - <a href="#sdts-files" class="toc">SDTS files</a>
  - <a href="#tiger-files" class="toc">TIGER files</a>
  - <a href="#linking-subset-of-features" class="toc">Linking subset of features</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.external* creates new vector map as a link to external OGR layer or PostGIS feature table. OGR (Simple Features Library) is part of the [GDAL](https://gdal.org) library, so you need to install GDAL to use *v.external* for external OGR layers. Note that a PostGIS feature table can be linked also using built-in *GRASS-PostGIS data driver* (requires GRASS to be built with PostgreSQL support).

## <span id="notes">NOTES</span>

The simple feature data model used by OGR (or PostGIS) is very different from the topological format used by GRASS. Instead of true topology, so called 'pseudo topology' is created for data linked by *v.external*. User should learn the difference between those two formats, because **some modules** working correctly with GRASS native data, **can produce wrong results** with input vector maps created by *v.external*.

**Limitations:**

Due to these data model differences *v.external* does not work with all data formats. In general, for all formats that do not have a key column (e.g. SHAPE file), attributes are not accessible, and attributes would get lost when modifying the geometries. Therefore it is generally not safe to link vector data with *v.external*. In many cases it does not make sense to use *v.external* linked data with simple features, instead vector data should be imported with *v.import* or *v.in.ogr* to get true topology support. Importantly, point cloud data which do not have topology, can be linked with *v.external* as long as there are no attributes attached to these point cloud data, or if the format of the point cloud data has a key column that allows linking vector geometries to attributes.

See *[v.db.connect](v.db.connect.html)* for an example of maintaining attributes in external DBMS in also writable mode.

### <span id="supported-ogr-vector-formats">Supported OGR vector formats</span>

To list supported OGR formats, type

<div class="code">

    v.external -f

</div>

For details see [GDAL web site](https://gdal.org/en/stable/drivers/vector/).

## <span id="examples">EXAMPLES</span>

### <span id="esri-shapefile">ESRI Shapefile</span>

Assuming that 'test_shape.shp' is located in directory '/home/user/shape_data'.

<div class="code">

    v.external input=/home/user/shape_data layer=test_shape output=grass_map

</div>

### <span id="postgis-layers">PostGIS layers</span>

By default, PostGIS links are created by built-in PostGIS support, ie. using *GRASS-PostGIS data driver*. If the environment variable `GRASS_VECTOR_OGR` exists, or GRASS is compiled without PostgreSQL support then GRASS will use OGR-PostgreSQL driver for creating a link.

List of layers for given data source can be printed by **-l** flag.

<div class="code">

    v.external input="PG:host=localhost user=postgres dbname=postgis" -l

    ...
    polymap
    ...

</div>

<div class="code">

    v.external input="PG:host=localhost user=postgres dbname=postgis" layer=polymap

</div>

Note: Authentication details (user password) can be preferably defined by *[db.login](db.login.html)*.

### <span id="mapinfo-files">MapInfo files</span>

Assuming that 'mapinfo_test' MapInfo file is located in the current directory (".").

<div class="code">

    v.external input=./ layer=mapinfo_test output=grass_map

</div>

### <span id="sdts-files">SDTS files</span>

Note: you have to select the CATD file

<div class="code">

    v.external input=CITXCATD.DDF output=cities

</div>

### <span id="tiger-files">TIGER files</span>

<div class="code">

    v.external input=input/2000/56015/ layer=CompleteChain,PIP output=t56015_all

</div>

### <span id="linking-subset-of-features">Linking subset of features</span>

By **where** option only subset of features can be linked. In the example below only one feature (in this case a vector tile) will be linked as a new GRASS vector map.

<div class="code">

    v.external in="PG:dbname=tiles" layer=wrs2_descending where="pr=191026"
    ...
    Number of areas: 1
    ...

</div>

## <span id="references">REFERENCES</span>

[OGR vector library C API](https://gdal.org/en/stable/api/) documentation

## <span id="see-also">SEE ALSO</span>

*[v.external.out](v.external.out.html), [v.clean](v.clean.html), [v.db.connect](v.db.connect.html), [v.import](v.import.html), [v.in.db](v.in.db.html), [v.in.ogr](v.in.ogr.html), [v.out.ogr](v.out.ogr.html)*

[GDAL Library](https://gdal.org/)  
[PostGIS](https://postgis.net/)

See also GRASS [user wiki page](https://grasswiki.osgeo.org/wiki/Working_with_external_data_in_GRASS_7) for more examples.

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
PostGIS support by Martin Landa, GeoForAll (OSGeoREL) Lab, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.external source code](https://github.com/OSGeo/grass/tree/main/vector/v.external) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.external))

Latest change: Thursday Sep 24 14:40:44 2026 in commit: d24a5e09d7cf9fa7c888aa5f1b9e03c4a92e88d1

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
