<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.redlist*** - importing of IUCN Red List Spatial Data

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html)

## SYNOPSIS

<div id="name">

**v.in.redlist**  

</div>

**v.in.redlist --help**  

<div id="synopsis">

**v.in.redlist** \[-**ls**\] **input**=*name* \[**output**=*name*\] \[**species_name**=*string*\] \[**dir**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
list species in IUCN Red List Spatial Data

**-s**  
save species list to a text file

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
name of the IUCN Red List Spatial Data shapefile

**output**=*name*  
name of the imported IUCN Red List Spatial Data

**species_name**=*string*  
name of species which should be imported

**dir**=*name*  
Directory where the species list will be found

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.redlist* imports [IUCN](https://www.iucn.org) [Red List](https://www.iucnredlist.org/) [Spatial Data](https://www.iucnredlist.org/resources/list/spatial-data). This data is by definition in WGS84 geographic coordinates.

By the *-l* flag species in column 'binomial' of the attribute table are listed. The species in column 'binomial' can be exported to a text file by the *-s* flag.

One of the species mentioned by *-l* or *-s* flag has to be specified for importing.

## <span id="example">EXAMPLE</span>

<div class="code">

      # list species in column 'binomial' of the attribute table by -l flag
      v.in.redlist -l input=GYMNOPHIONA.shp

      # export species in column 'binomial' of the attribute table into a text file by -s flag
      v.in.redlist -s input=GYMNOPHIONA.shp dir=C:\data\iucn\GYMNOPHIONA

      # import spatial data for a user defined species
      v.in.redlist input=GYMNOPHIONA.shp /
      output=Scolecomorphus_vittatus species_name=Scolecomorphus vittatus
     

</div>

## <span id="see-also">SEE ALSO</span>

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## <span id="author">AUTHOR</span>

Helmut Kudrnovsky

## SOURCE CODE

Available at: [v.in.redlist source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.redlist) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.redlist))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
