<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.extract*** - Extracts specified categories of an integer input map.

## KEYWORDS

[raster](raster.html), [extract](topic_extract.html), [extent](keywords.html#extent), [category](keywords.html#category)

## SYNOPSIS

<div id="name">

**r.extract**  

</div>

**r.extract --help**  

<div id="synopsis">

**r.extract** \[-**cs**\] **input**=*name* **output**=*name* **cats**=*range* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Clip to minimum extent

**-s**  
Output reclassified map instead of true map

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**cats**=*range* **\[required\]**  
Category values

Example: 1,3,7-9,13

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This module extracts selected categories from an integer raster map into a new raster, similarly to *[v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)* for vectors. The categories and color table are preserved.

The category values can be specified as:

- cat1,cat2,...
- cat1-cat3
- cat1-
- -cat1
- and their combination: -cat1,cat2,cat3-cat6

The extent of the new raster can be changed with flag **-c** to fit the extent of the extracted data. When using flag **-s** output raster is a reclassified input raster (see *[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)* for details).

## <span id="notes">NOTES</span>

This implementation supports only integer raster maps (type CELL).

## <span id="examples">EXAMPLES</span>

The following examples are using the full North Carolina sample dataset. We will extract certain zipcodes. First print zipcodes raster info:

<div class="code">

    g.region raster=zipcodes -p
    r.info zipcodes -rg

</div>

    ...
    rows=1350
    cols=1500
    min=27511
    max=27610
    ...

Now we extract 2 categories and automatically adjust the raster extent to fit the extracted data.

<div class="code">

    r.extract input=zipcodes output=selected_zipcodes cats=27605,27601 -c
    r.info selected_zipcodes -rg

</div>

    ...
    rows=404
    cols=377
    min=27601
    max=27605
    ...

## <span id="see-also">SEE ALSO</span>

*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)* (used in this implementation)  
*[v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)* (for extracting vector data)

## <span id="author">AUTHOR</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.extract source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.extract) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.extract))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
