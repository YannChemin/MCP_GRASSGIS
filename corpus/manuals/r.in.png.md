<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.png*** - Imports non-georeferenced PNG format image.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [PNG](keywords.html#PNG)

## SYNOPSIS

<div id="name">

**r.in.png**  

</div>

**r.in.png --help**  

<div id="synopsis">

**r.in.png** \[-**fh**\] **input**=*name* **output**=*name* \[**title**=*string*\] \[**gamma**=*float*\] \[**alpha**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Create floating-point map (0.0 - 1.0)

**-h**  
Output image file header only and exit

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
Name of input file

**output**=*name* **\[required\]**  
Name for output raster map

**title**=*string*  
Title for created raster map

**gamma**=*float*  
Display gamma

**alpha**=*float*  
Alpha threshold

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.png* imports a non-georeferenced Portable Network Graphics (PNG) image as a GRASS raster map. Georeferencing .wld files are not supported, for that *r.import* can be used.

## <span id="notes">NOTES</span>

In order to assign georeferencing after import use *r.region*.

## <span id="see-also">SEE ALSO</span>

*[r.import](r.import.html), [r.in.gdal](r.in.gdal.html), [r.out.png](r.out.png.html), [r.region](r.region.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro  
Alex Shevlakov  
Glynn Clements

## SOURCE CODE

Available at: [r.in.png source code](https://github.com/OSGeo/grass/tree/main/raster/r.in.png) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.in.png))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
