<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***wxpyimgview*** - Views BMP images from the PNG driver.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**wxpyimgview**  

</div>

**wxpyimgview --help**  

<div id="synopsis">

**wxpyimgview** **image**=*name* \[**percent**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input image file

**percent**=*integer*  
Percentage of CPU time to use

Default: *10*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*wxpyimgview* is a simple wxWidgets image viewer for 32-bpp BMP images, as can be created with the *[PNG](pngdriver.html)* and *[cairo](cairodriver.html)* drivers. The display is continually refreshed.

## <span id="notes">NOTES</span>

The display driver must be configure to map the file, with *GRASS_RENDER_FILE_MAPPED=TRUE*. This ensures that the file will remain a constant size, rather than being truncated whenever it is updated.

## <span id="see-also">SEE ALSO</span>

*[PNG driver](pngdriver.html), [cairo driver](cairodriver.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [wxpyimgview source code](https://github.com/OSGeo/grass/tree/main/scripts/wxpyimgview) ([history](https://github.com/OSGeo/grass/commits/main/scripts/wxpyimgview))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
