<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.type*** - Changes type of vector features.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [editing](keywords.html#editing), [area](keywords.html#area), [line](keywords.html#line), [point](keywords.html#point)

## SYNOPSIS

<div id="name">

**v.type**  

</div>

**v.type --help**  

<div id="synopsis">

**v.type** **input**=*name* \[**layer**=*string*\] **output**=*name* **from_type**=*string* **to_type**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**output**=*name* **\[required\]**  
Name for output vector map

**from_type**=*string* **\[required\]**  
Feature type to convert from

Options: *point, line, boundary, centroid, face, kernel*

Default: *line*

**to_type**=*string* **\[required\]**  
Feature type to convert to

Options: *point, line, boundary, centroid, face, kernel*

Default: *boundary*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.type* changes the type of geometry primitives.

The following vector object types are defined in GRASS:

- point: a point;
- line: a directed sequence of connected vertices with two endpoints called nodes;
- boundary: the border line describing an area;
- centroid: a point within a closed ring of boundaries;
- area: the topological composition of a closed ring of boundaries and a centroid;
- face: a 3D area;
- kernel: a 3D centroid in a volume (not yet implemented);
- volume: a 3D corpus, the topological composition of faces and kernel (not yet implemented).

Lines and boundaries can be composed of multiple vertices.

Area topology also holds information about isles. These isles are located within that area, not touching the boundaries of the outer area. Isles are holes inside the area, and can consist of one or more areas. They are used internally to maintain correct topology for areas.

## <span id="examples">EXAMPLES</span>

*Convert lines to area boundaries*  

<div class="code">

    v.type input=map_l output=map_b from_type=line to_type=boundary

</div>

In order to create areas, centroids must be added with **v.centroids**.

## <span id="see-also">SEE ALSO</span>

*[v.centroids](v.centroids.html), [v.to.points](v.to.points.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.type source code](https://github.com/OSGeo/grass/tree/main/vector/v.type) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.type))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
