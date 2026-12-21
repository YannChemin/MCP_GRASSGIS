<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.aster*** - Georeference, rectify, and import Terra-ASTER imagery and relative DEMs using gdalwarp.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [imagery](keywords.html#imagery), [ASTER](keywords.html#ASTER), [elevation](keywords.html#elevation)

## SYNOPSIS

<div id="name">

**r.in.aster**  

</div>

**r.in.aster --help**  

<div id="synopsis">

**r.in.aster** **input**=*name* **proctype**=*string* **band**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Name of input ASTER image

**proctype**=*string* **\[required\]**  
ASTER imagery processing type (Level 1A, Level 1B, or relative DEM)

Options: *L1A, L1B, L1T, DEM*

Default: *L1B*

**band**=*string* **\[required\]**  
List L1A L1B or L1T band to translate (1,2,3n,...), or enter 'all' to translate all bands

Default: *all*

**output**=*name* **\[required\]**  
Base name for output raster map (band number will be appended to base name)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.aster* rectifies, georeferences, and imports Terra-ASTER imagery to current project using gdalwarp, hdf 4, and r.in.gdal, using projection parameters from g.proj. It can import Level 1A, Level 1B, their relative DEM products, and Level 1T.

The program may be run interactively or non-interactively from the command line. In either case, the user must specify an **input** \*.hdf file name, the **type** of processing used, the image **band** to import, and an **output** GRASS raster map name.

The **type** parameter can take values of L1A, L1B, L1T or DEM.

The **band** parameter can take values of 1, 2, 3n, 3b, 4-14

## <span id="notes">NOTES</span>

*r.in.aster* requires GDAL library to be in the user's path and the hdf 4 driver to be installed. The GDAL library must be compiled with hdf support.

## <span id="authors">AUTHORS</span>

Michael Barton, Arizona State University and Paul Kelly

## SOURCE CODE

Available at: [r.in.aster source code](https://github.com/OSGeo/grass/tree/main/scripts/r.in.aster) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.in.aster))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
