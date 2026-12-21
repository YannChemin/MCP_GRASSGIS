<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.out.file*** - Saves the contents of the active display monitor to a graphics file.

## KEYWORDS

[display](display.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**d.out.file**  

</div>

**d.out.file --help**  

<div id="synopsis">

**d.out.file** **output**=*name* **format**=*string* \[**size**=*width,height*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output file

**format**=*string* **\[required\]**  
Graphics file format

Options: *png, jpg, bmp, gif, tif*

Default: *png*

**size**=*width,height*  
Width and height of output image

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.out.file* saves the content of the currently selected monitor into graphic file. The active monitor can be selected with *d.mon*. *d.out.file* can be run from GUI Console tab, too.

## <span id="see-also">SEE ALSO</span>

*[d.redraw](d.redraw.html), [d.erase](d.erase.html), [d.rast](d.rast.html), [d.vect](d.vect.html), [d.mon](d.mon.html)*

## <span id="author">AUTHOR</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [d.out.file source code](https://github.com/OSGeo/grass/tree/main/scripts/d.out.file) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.out.file))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
