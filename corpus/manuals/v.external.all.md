<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.external.all*** - Links all OGR layers available in given OGR datasource.

## KEYWORDS

[vector](vector.html), [external](topic_external.html)

## SYNOPSIS

<div id="name">

**v.external.all**  

</div>

**v.external.all --help**  

<div id="synopsis">

**v.external.all** \[-**l**\] **input**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List available layers in data source and exit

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#postgis" class="toc">PostGIS</a>
  - <a href="#esri-shapefile" class="toc">Esri Shapefile</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.external.all* creates (using *[v.external](https://grass.osgeo.org/grass-stable/manuals/v.external.html)*) in the current mapset new pseudo-vector maps for all OGR layers from given OGR datasource (**input** option).

## <span id="examples">EXAMPLES</span>

### <span id="postgis">PostGIS</span>

List available feature tables in given PostGIS database

<div class="code">

    v.external.all -l input=PG:dbname=pgis_nc

    PostGIS database contains 55 feature table(s):
    boundary_county
    boundary_municp
    bridges
    busroute1
    busroute11
    busroute6
    busroute_a
    busroutesall
    busstopsall
    censusblk_swwake
    census_wake2000
    ...

</div>

Create links (ie. pseudo-vector maps) in the current mapset for all PostGIS feature tables

<div class="code">

    v.external.all input=PG:dbname=pgis_nc

</div>

### <span id="esri-shapefile">Esri Shapefile</span>

<div class="code">

    v.external.all -l input=~/geodata/ncshape/
    Data source (format 'ESRI Shapefile')
    contains 44 layers:
    poi_names_wake
    schools_wake
    urbanarea
    geodetic_swwake_pts
    usgsgages
    busroute_a
    busroute6
    hospitals
    ...

</div>

<div class="code">

    v.external.all -l input=~/geodata/ncshape/

</div>

## <span id="author">AUTHOR</span>

Martin Landa, Czech Technical University in Prague

## SOURCE CODE

Available at: [v.external.all source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.external.all) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.external.all))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
