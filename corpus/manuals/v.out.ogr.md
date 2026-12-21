<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.ogr*** - Exports a vector map layer to any of the supported OGR vector formats.  
By default a vector map layer is exported to OGC GeoPackage format.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [output](keywords.html#output), [OGR](keywords.html#OGR)

## SYNOPSIS

<div id="name">

**v.out.ogr**  

</div>

**v.out.ogr --help**  

<div id="synopsis">

**v.out.ogr** \[-**uasce2mnl**\] **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* **format**=*string* \[**output_layer**=*string*\] \[**output_type**=*string*\[,*string*,...\]\] \[**dsco**=*string*\[,*string*,...\]\] \[**lco**=*string*\[,*string*,...\]\] \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-u**  
Open an existing OGR datasource for update

**-a**  
Append to existing layer

A new OGR layer is created if it does not exist

**-s**  
Skip export of GRASS category ID ('cat') attribute

**-c**  
Also export features without category (not labeled). Otherwise only features with category are exported.

**-e**  
Use ESRI-style .prj file format (applies to Shapefile output only)

**-2**  
Force 2D output even if input is 3D (applies to Shapefile output only)

Useful if input is 3D but all z coordinates are identical

**-m**  
Export vector data as multi-features

**-n**  
Create a new empty layer in defined OGR datasource and exit. Nothing is read from input.

**-l**  
List supported output formats and exit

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
Name of input vector map to export

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**type**=*string\[,*string*,...\]*  
Feature type(s)

Combination of types is not supported by all output formats. Default is to use first type found in input vector map.

Options: *point, line, boundary, centroid, area, face, kernel, auto*

Default: *auto*

**output**=*name* **\[required\]**  
Name of output OGR datasource

For example: ESRI Shapefile: filename or directory for storage  
            PostGIS database: connection string

**format**=*string* **\[required\]**  
Data format to write

Options: *AmigoCloud, BAG, CSV, Carto, DGN, DXF, ESRI_Shapefile, Elasticsearch, FITS, FlatGeobuf, GML, GMLAS, GPKG, GPSBabel, GPX, GeoJSON, GeoJSONSeq, GeoRSS, Geoconcept, Interlis_1, Interlis_2, JML, JP2OpenJPEG, JSONFG, KML, LIBKML, MBTiles, MSSQLSpatial, MVT, MapInfo_File, MapML, Memory, MiraMonVector, MySQL, NGW, ODS, OGR_GMT, OpenFileGDB, PCIDSK, PDF, PDS4, PGDUMP, PMTiles, PostgreSQL, S57, SQLite, Selafin, VDV, VICAR, WAsP, XLSX, netCDF*

Default: *GPKG*

**output_layer**=*string*  
Name for output OGR layer. If not specified, input name is used

For example: ESRI Shapefile: shapefile name  
            PostGIS database: table name

**output_type**=*string\[,*string*,...\]*  
Optionally change default output type

Options: *line, boundary*

Default:

**line**: export area boundaries as linestrings

**boundary**: export lines as polygons

**dsco**=*string\[,*string*,...\]*  
OGR dataset creation option (format specific, NAME=VALUE)

Default:

**lco**=*string\[,*string*,...\]*  
OGR layer creation option (format specific, NAME=VALUE)

Default:

**method**=*string*  
Method to use for export, default is fast export, use slow export in case of problems with the fast method

Options: *fast, slow*

Default: *fast*

**fast**: new, faster method

**slow**: old, slower method

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#export-to-ogc-geopackage" class="toc">Export to OGC GeoPackage</a>
  - <a href="#export-to-esri-shapefile" class="toc">Export to ESRI Shapefile</a>
  - <a href="#export-to-gml" class="toc">Export to GML</a>
  - <a href="#export-to-postgresql/postgis" class="toc">Export to PostgreSQL/PostGIS</a>
  - <a href="#export-to-kml-(google-earth)" class="toc">Export to KML (Google Earth)</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.out.ogr* converts GRASS vector map layer to any of the supported [OGR](https://gdal.org/) vector formats (including OGC GeoPackage, ESRI Shapefile, SpatiaLite or GML).

OGR (Simple Features Library) is part of the [GDAL](https://gdal.org) library, so you need to install this library to use *v.out.ogr*.

The OGR library supports many various formats including:

- [OGC GeoPackage](https://gdal.org/en/stable/drivers/vector/gpkg.html)
- [ESRI Shapefile](https://gdal.org/en/stable/drivers/vector/shapefile.html)
- [PostGIS](https://gdal.org/en/stable/drivers/vector/pg.html)
- [SpatiaLite](https://gdal.org/en/stable/drivers/vector/sqlite.html)
- [CSV](https://gdal.org/en/stable/drivers/vector/csv.html)
- [GML](https://gdal.org/en/stable/drivers/vector/gml.html)
- [KML](https://gdal.org/en/stable/drivers/vector/kml.html)
- [Mapinfo File](https://gdal.org/en/stable/drivers/vector/mitab.html)
- [TIGER](https://gdal.org/en/stable/drivers/vector/tiger.html)
- ... and many others

The list of supported formats is printed with the *-l* flag.

For further available other supported formats go [here](https://gdal.org/en/stable/drivers/vector/).

## <span id="notes">NOTES</span>

By default, islands will appear as holes inside surrounding areas. To export polygons with holes into, e.g., a Esri Shapefile, and make the holes appear as filled areas, the flag **-c** has to be used.

*v.out.ogr* exports 3D vector data as 2.5D simple features if possible (not supported by all formats). For exporting 3D vector data as 2D simple features, use **-2** flag.

By default, *v.out.ogr* converts GRASS vector data to single simple features. If GRASS feature has more categories defined in the given **layer**, then this feature is exported multiple times. GRASS features without category are skipped by default. To export features also without category, the **-c** flag must be given.

When **-m** flag is given, *v.out.ogr* export GRASS vector data as multi-features. Multi-feature is formed by GRASS features with the same category. When **-c** flag is given, the module also export GRASS features without category as one multi-feature. Note that multi-features are not supported by all formats.

ESRI Shapefile export: note that due to the DBF table specifications column names may not be longer than 10 characters.

Performance: export to SQLite based formats including OGC GeoPackage may become faster with the environmental variable `OGR_SQLITE_CACHE=1024` being set (value depends on available RAM, see [OGR ConfigOptions](https://trac.osgeo.org/gdal/wiki/ConfigOptions#OGR_SQLITE_CACHE)).

## <span id="examples">EXAMPLES</span>

### <span id="export-to-ogc-geopackage">Export to OGC GeoPackage</span>

Export lines from a GRASS vector map to OGC GeoPackage format:

<div class="code">

    v.out.ogr input=roadsmajor type=line output=roadsmajor.gpkg

</div>

Export areas from GRASS vector map to OGC GeoPackage format, converting islands (holes) to filled polygons:

<div class="code">

    v.out.ogr -c input=areas_islands type=area output=areas_islands.gpkg

</div>

Export mixed geometry type GRASS vector map to OGC GeoPackage format:

<div class="code">

    v.out.ogr input=generic_vector output=mixed_geometry.gpkg

</div>

### <span id="export-to-esri-shapefile">Export to ESRI Shapefile</span>

Export lines from GRASS vector map to Shapefile format:

<div class="code">

    v.out.ogr input=roadsmajor type=line format=ESRI_Shapefile output=lines.shp

</div>

Export areas from GRASS vector map to Shapefile format, converting islands (holes) to filled polygons:

<div class="code">

    v.out.ogr -c input=areas_islands type=area format=ESRI_Shapefile output=areas_islands.shp

</div>

Export 3D lines from GRASS vector map to Shapefile format:

<div class="code">

    v.out.ogr input=lines_3d type=line format=ESRI_Shapefile output=lines_3d.shp lco="SHPT=ARCZ"

</div>

Export 3D points (e.g., Lidar points) from GRASS vector map to Shapefile format

<div class="code">

    v.out.ogr points_3d type=point format=ESRI_Shapefile output=points_3d.shp lco="SHPT=POINTZ"

</div>

Export 3D faces from GRASS vector map to Shapefile format:

<div class="code">

    v.out.ogr input=objects_3d type=face format=ESRI_Shapefile output=faces_3d.shp lco="SHPT=POLYGONZ"

</div>

Export 3D faces from GRASS vector map to Shapefile format, automatic 3D setting:

<div class="code">

    v.out.ogr input=objects_3d type=face format=ESRI_Shapefile output=faces_3d.shp"

</div>

### <span id="export-to-gml">Export to GML</span>

Export lines from GRASS vector map to GML format (generates '/tmp/testogr.gml' file with layer 'testogr'):

<div class="code">

    v.out.ogr input=multi type=line output=/tmp/testogr.gml output_layer=testogr format=GML

</div>

### <span id="export-to-postgresql/postgis">Export to PostgreSQL/PostGIS</span>

Export areas from GRASS vector map to PostGIS database:

<div class="code">

    v.out.ogr input=polygons type=area output="PG:host=localhost dbname=postgis user=postgres" output_layer=polymap format=PostgreSQL

</div>

*Note:* For exporting GRASS vector data to PostGIS database can be also used *[v.out.postgis](v.out.postgis.html)* module. This module is not based on OGR library and supports beside simple features also topological format (PostGIS Topology).

### <span id="export-to-kml-(google-earth)">Export to KML (Google Earth)</span>

Export faces (3D vectors) from GRASS vector map to KML format for Google Earth:

<div class="code">

    v.out.ogr input=buildings_3d output=buildings_3d.kml output_layer=buildings_3d format=KML type=face

</div>

Generate and export GRASS vector "asteroid" map (faces, 3D vectors) to KML format for Google Earth:

<div class="code">

    # near Raleigh (NC, USA)
    g.region n=35.73952587 s=35.73279182 w=-78.68263928 e=-78.67499517

    # two layers of random points
    v.random -z output=random3d_a n=10 zmin=0 zmax=200
    v.random -z output=random3d_b n=15 zmin=400 zmax=600

    # merge into one 3D points map
    v.patch input=random3d_a,random3d_b output=random3d

    # generate 3D convex hull
    v.hull input=random3d output="random3d_hull"

    # export to KML 3D
    v.out.ogr input=random3d_hull output=random3d_hull.kml format=KML type=face dsco="AltitudeMode=absolute"

    # now open KML file 'random3d_hull.kml' in Google Earth or NASA WorldWind or ...

</div>

## <span id="references">REFERENCES</span>

- [OGR vector library](https://gdal.org/)
- [OGR vector library C API](https://gdal.org/api/) documentation

## <span id="see-also">SEE ALSO</span>

*[v.out.postgis](v.out.postgis.html), [db.out.ogr](db.out.ogr.html), [v.external](v.external.html), [v.external.out](v.external.out.html), [v.in.ogr](v.in.ogr.html), [v.pack](v.pack.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
Some contributions: Markus Neteler  
Multi-feature support by Martin Landa, Czech Technical University in Prague, 2013

## SOURCE CODE

Available at: [v.out.ogr source code](https://github.com/OSGeo/grass/tree/main/vector/v.out.ogr) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.out.ogr))

Latest change: Thursday Oct 15 17:50:08 2026 in commit: 5fdda25d42769d5088e5b6c5c5b45dad07b9e0f2

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
