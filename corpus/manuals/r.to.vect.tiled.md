<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.to.vect.tiled*** - Converts a raster map into vector tiles.

## KEYWORDS

[raster](raster.html), [conversion](topic_conversion.html), [geometry](keywords.html#geometry), [vectorization](keywords.html#vectorization), [tiling](keywords.html#tiling)

## SYNOPSIS

<div id="name">

**r.to.vect.tiled**  

</div>

**r.to.vect.tiled --help**  

<div id="synopsis">

**r.to.vect.tiled** \[-**svzbtp**\] **input**=*name* **output**=*string* **type**=*string* \[**column**=*name*\] \[**x**=*integer*\] \[**y**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Smooth corners of linear features

**-v**  
Use raster values as categories instead of unique sequence (CELL only)

**-z**  
Write raster values as z coordinate

Table is not created. Currently supported only for points.

**-b**  
Do not build vector topology

Recommended for massive point conversion

**-t**  
Do not create attribute table

**-p**  
Patch the tiles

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

**output**=*string* **\[required\]**  
Output base name

**type**=*string* **\[required\]**  
Feature type

Options: *point, line, area*

**column**=*name*  
Name of attribute column to store value

Name must be SQL compliant

Default: *value*

**x**=*integer*  
Number of tiles in x direction

Default: *2*

**y**=*integer*  
Number of tiles in y direction

Default: *2*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.to.vect.tiled* vectorizes the **input** raster map and produces several tiled vector maps covering the current region.

Vectorizing a large raster map with *r.to.vect* can require a lot of memory. In these cases, *r.to.vect.tiled* can reduce memory usage by vectorizing each tile separately.

The tiles are optionally patched together with the *-p* flag.

## <span id="see-also">SEE ALSO</span>

*[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [v.patch](https://grass.osgeo.org/grass-stable/manuals/v.patch.html), [r.thin](https://grass.osgeo.org/grass-stable/manuals/r.thin.html), [v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [r.to.vect.tiled source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.to.vect.tiled) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.to.vect.tiled))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
