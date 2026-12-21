<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.png*** - Export vector map as PNG

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [PNG](keywords.html#PNG)

## SYNOPSIS

<div id="name">

**v.out.png**  

</div>

**v.out.png --help**  

<div id="synopsis">

**v.out.png** \[-**w**\] **input**=*name* **output**=*name* \[**rgb_column**=*string*\] \[**compression**=*integer*\] \[**width**=*integer*\] \[**height**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
Output world file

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
Name of input vector map

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for new PNG file

Name for output file

**rgb_column**=*string*  
Name of color definition column

**compression**=*integer*  
Compression level of PNG file

(0 = none, 1 = fastest, 9 = best)

Options: *0-9*

Default: *6*

**width**=*integer*  
Width of PNG file

Default: *640*

**height**=*integer*  
Height of PNG file

Default: *480*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.out.png* exports a GRASS vector map in non-georeferenced Portable Network Graphics (PNG) image format, respecting the current region resolution and bounds. By default it look for a color table, set using [v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html) you can also set the attribute table where read the feature color.

Optionally the user can choose to export a World File (.wld) to provide basic georeferencing support using the **-w** flag.

## <span id="see-also">SEE ALSO</span>

*[r.out.png](https://grass.osgeo.org/grass-stable/manuals/r.out.png.html), [r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html), [r.in.png](https://grass.osgeo.org/grass-stable/manuals/r.in.png.html), [v.colors.png](https://grass.osgeo.org/grass-stable/manuals/v.colors.html)*

## <span id="authors">AUTHORS</span>

Luca Delucchi  
World file support by Anika Bettge and Markus Neteler

## SOURCE CODE

Available at: [v.out.png source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.out.png) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.out.png))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
