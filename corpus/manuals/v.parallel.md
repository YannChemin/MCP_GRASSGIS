<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.parallel*** - Creates parallel line to input vector lines.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [buffer](keywords.html#buffer), [line](keywords.html#line)

## SYNOPSIS

<div id="name">

**v.parallel**  

</div>

**v.parallel --help**  

<div id="synopsis">

**v.parallel** \[-**rb**\] **input**=*name* \[**layer**=*string*\] **output**=*name* **distance**=*float* \[**minordistance**=*float*\] \[**angle**=*float*\] **side**=*string* \[**tolerance**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Make outside corners round

**-b**  
Create buffer-like parallel lines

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

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**output**=*name* **\[required\]**  
Name for output vector map

**distance**=*float* **\[required\]**  
Offset along major axis in map units

Options: *0-100000000*

**minordistance**=*float*  
Offset along minor axis in map units

Options: *0-100000000*

**angle**=*float*  
Angle of major axis in degrees

Default: *0*

**side**=*string* **\[required\]**  
Side

Options: *left, right, both*

Default: *right*

**left**: Parallel line is on the left

**right**: Parallel line is on the right

**both**: Parallel lines on both sides

**tolerance**=*float*  
Tolerance of arc polylines in map units

Options: *0-100000000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.parallel* creates parallel lines to the input vector lines which can be used as half-buffers.

## <span id="notes">NOTES</span>

Usage of **-b** flag will overrule the **side** parameter.

## <span id="known-issues">KNOWN ISSUES</span>

There is a problem with side-offset parallel line generation for inside corners. To avoid this problem, the **-b** flag might be used.

## <span id="see-also">SEE ALSO</span>

*[v.buffer](v.buffer.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek  
Rewritten by Rosen Matev (with support through the Google Summer of Code program 2008)

## SOURCE CODE

Available at: [v.parallel source code](https://github.com/OSGeo/grass/tree/main/vector/v.parallel) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.parallel))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
