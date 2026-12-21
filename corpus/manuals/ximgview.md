<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***ximgview*** - View BMP images from the PNG driver.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [raster](keywords.html#raster), [vector](keywords.html#vector), [visualization](keywords.html#visualization)

## SYNOPSIS

<div id="name">

**ximgview**  

</div>

**ximgview --help**  

<div id="synopsis">

**ximgview** **image**=*name* \[**percent**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**image**=*name* **\[required\]**  
Image file

**percent**=*integer*  
Percentage of CPU time to use

Default: *10*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*ximgview* is a simple X11 image viewer for 32-bpp BMP images, as can be created with the *[PNG](pngdriver.html)* and *[cairo](cairodriver.html)* drivers. The display is continually refreshed.

## <span id="notes">NOTES</span>

The display driver must be configure to map the file, with *GRASS_RENDER_FILE_MAPPED=TRUE*. This ensures that the file will remain a constant size, rather than being truncated whenever it is updated.

## <span id="example">EXAMPLE</span>

(bash shell syntax)

<div class="code">

    export GRASS_RENDER_FILE=map.bmp
    export GRASS_RENDER_WIDTH=640
    export GRASS_RENDER_HEIGHT=480
    export GRASS_RENDER_IMMEDIATE=PNG
    export GRASS_RENDER_FILE_MAPPED=TRUE
    export GRASS_RENDER_FILE_READ=TRUE

    d.erase
    ximgview $GRASS_RENDER_FILE percent=50 &
    d.rast elevation.dem
    d.vect roads

</div>

## <span id="see-also">SEE ALSO</span>

*[PNG driver](pngdriver.html), [cairo driver](cairodriver.html), [wxpyimgview](wxpyimgview.html)*  
*[variables](variables.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [ximgview source code](https://github.com/OSGeo/grass/tree/main/visualization/ximgview) ([history](https://github.com/OSGeo/grass/commits/main/visualization/ximgview))

Latest change: Monday Nov 23 17:24:40 2026 in commit: 3c111629dc9f840f8b2766fe0a6bd946d37cfed1

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
