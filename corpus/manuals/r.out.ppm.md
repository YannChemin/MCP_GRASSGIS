<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.ppm*** - Converts a GRASS raster map to a PPM image file.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**r.out.ppm**  

</div>

**r.out.ppm --help**  

<div id="synopsis">

**r.out.ppm** \[-**gh**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Output greyscale instead of color

**-h**  
Suppress printing of PPM header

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

**output**=*name*  
Name for new PPM file (use '-' for stdout)

Default: *\<rasterfilename\>.ppm*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#hints" class="toc">HINTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.ppm* converts a GRASS raster map into a PPM image at the pixel resolution of the CURRENTLY DEFINED REGION. To get the resolution and region settings of the raster map, run:

<div class="code">

    g.region -p raster=[mapname]

</div>

before running *r.out.ppm*.

By default the PPM file created is 24-bit color, rawbits storage. You can use the **-g** flag to force *r.out.ppm* to output an 8-bit greyscale instead. The greyscale conversion uses the NTSC conversion:

<div class="code">

    Y = .30*Red + .59*Green + .11*Blue

</div>

One pixel is written for each cell value, so if `ew_res` and `ns_res` differ, the aspect ratio of the resulting image will be off.

## <span id="notes">NOTES</span>

A few ppm file comments are written: the name of the GRASS raster map, resolution, etc. Although these are perfectly legal, I've found one PD image utility that chokes on them, so if you need a commentless PPM file, use '`out=- > outfile.ppm`'. (When sending output to stdout, no comments are written.)

## <span id="hints">HINTS</span>

You can create a PNG image with NULL values represented by a transparent background by using the [PNG driver](pngdriver.html) with [GRASS_RENDER_TRANSPARENT](variables.html) set to TRUE. Alternatively, you can use the *pnmtopng* program from [netpbm](https://netpbm.sourceforge.net) to do this:

<div class="code">

    r.out.ppm raster
    pnmtopng -transparent white raster.ppm > raster.png

</div>

## <span id="see-also">SEE ALSO</span>

*[d.out.file](d.out.file.html), [r.out.ascii](r.out.ascii.html), [r.out.gdal](r.out.gdal.html), [r.out.mpeg](r.out.mpeg.html), [r.out.png](r.out.png.html), [r.out.ppm3](r.out.ppm3.html)*

## <span id="author">AUTHOR</span>

Bill Brown, UIUC

## SOURCE CODE

Available at: [r.out.ppm source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.ppm) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.ppm))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
