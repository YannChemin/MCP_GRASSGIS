<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.image.mosaic*** - Mosaics several images and extends colormap.

## KEYWORDS

[imagery](imagery.html), [geometry](topic_geometry.html), [mosaicking](keywords.html#mosaicking)

## SYNOPSIS

<div id="name">

**i.image.mosaic**  

</div>

**i.image.mosaic --help**  

<div id="synopsis">

**i.image.mosaic** **input**=*name*\[,*name*,...\] **output**=*name* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of input raster map(s)

**output**=*name* **\[required\]**  
Name for output raster map

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.image.mosaic* mosaics several images or raster maps using the GRASS map calculator, and extends the colormap to the range of all images.

## <span id="see-also">SEE ALSO</span>

*[r.patch](r.patch.html), [r.mapcalc](r.mapcalc.html)*

## <span id="authors">AUTHORS</span>

Markus Neteler, ITC-Irst, Trento, Italy Updated to GRASS 5.7 by Michael Barton, Arizona State University

## SOURCE CODE

Available at: [i.image.mosaic source code](https://github.com/OSGeo/grass/tree/main/scripts/i.image.mosaic) ([history](https://github.com/OSGeo/grass/commits/main/scripts/i.image.mosaic))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
