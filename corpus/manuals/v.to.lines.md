<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.to.lines*** - Converts vector polygons or points to lines.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [area](keywords.html#area), [line](keywords.html#line), [point](keywords.html#point)

## SYNOPSIS

<div id="name">

**v.to.lines**  

</div>

**v.to.lines --help**  

<div id="synopsis">

**v.to.lines** **input**=*name* **output**=*name* \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input vector map

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output vector map

**method**=*string*  
Method used for point interpolation

Options: *delaunay*

Default: *delaunay*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#area-to-line-conversion" class="toc">Area to line conversion</a>
  - <a href="#point-to-line-conversion" class="toc">Point to line conversion</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.to.lines* converts vector polygons (boundaries) to lines as well as vector points to lines via triangulations.

## <span id="notes">NOTES</span>

*v.to.lines* is able to convert point data (via triangulation) and areas to lines (via boundary to line conversion). This script is a wrapper script to *v.category*, *v.delaunay*, and *v.edit*.

In order to convert an ordered list of coordinates (ASCII table with x,y\[,z\] coordinates) into vector lines, use *v.in.lines*.

## <span id="examples">EXAMPLES</span>

The examples are for the North Carolina sample dataset:

### <span id="area-to-line-conversion">Area to line conversion</span>

<div class="code">

    v.to.lines input=boundary_municp output=boundary_municp_lines

</div>

### <span id="point-to-line-conversion">Point to line conversion</span>

<div class="code">

    v.to.lines input=geodetic_pts output=geodetic_pts_lines

</div>

## <span id="see-also">SEE ALSO</span>

*[v.category](v.category.html), [v.delaunay](v.delaunay.html), [v.edit](v.edit.html), [v.in.lines](v.in.lines.html), [v.to.points](v.to.points.html), [v.type](v.type.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach

## SOURCE CODE

Available at: [v.to.lines source code](https://github.com/OSGeo/grass/tree/main/scripts/v.to.lines) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.to.lines))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
