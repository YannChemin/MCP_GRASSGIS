<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.components*** - Computes strongly and weakly connected components in the network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [components](keywords.html#components)

## SYNOPSIS

<div id="name">

**v.net.components**  

</div>

**v.net.components --help**  

<div id="synopsis">

**v.net.components** \[-**a**\] **input**=*name* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] \[**arc_column**=*name*\] \[**arc_backward_column**=*name*\] \[**node_column**=*string*\] **output**=*name* **method**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Add points on nodes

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

**arc_layer**=*string*  
Arc layer

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**node_layer**=*string*  
Node layer

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *2*

**arc_column**=*name*  
Arc forward/both direction(s) cost column (number)

**arc_backward_column**=*name*  
Arc backward direction cost column (number)

**node_column**=*string*  
Node cost column (number)

**output**=*name* **\[required\]**  
Name for output vector map

**method**=*string* **\[required\]**  
Type of components

Options: *weak, strong*

**weak**: Weakly connected components

**strong**: Strongly connected components

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.net.components* computes the weakly and strongly connected components in a network.

## <span id="notes">NOTES</span>

Two nodes, *u* and *v* are in the same strongly connected component if there are directed paths from *u* to *v* and from *v* to *u*. The nodes are in the same weakly connected component if, ignoring edge directions, there is a path between them.

The type of components is specified by **method** parameter. *v.net.components* creates a table and links it to layer 1. This table contains only two integer columns: *cat* and *comp*. If a point or both endpoints of a line belong to the same component then the point/line is written to the output map and appropriate information is stored in the table. If **-a** flag is set then new points are added on the nodes without points. These points have category numbers larger than any category used in the input map.

One-way roads can be defined by assigning a cost of -1 to the appropriate cost column (**arc_column** or **arc_backward_column**). This affects only strongly connected components. Network nodes can be closed by assigning a cost of -1 to the node cost column. All nodes with a cost \< 0 can not be traversed and are end points, while all nodes with a cost ≥ 0 can be traversed. This affects both weakly and strongly connected components.

## <span id="examples">EXAMPLES</span>

Any road network should form a single strongly connected component. Otherwise, it is impossible to travel between some places.

<div class="code">

    v.net.components input=roads output=roads_components method=strong

</div>

## <span id="see-also">SEE ALSO</span>

*[v.net](v.net.html), [v.category](v.category.html)*

## <span id="authors">AUTHORS</span>

Daniel Bundala, Google Summer of Code 2009, Student  
Wolf Bergenheim, Mentor  
Markus Metz

## SOURCE CODE

Available at: [v.net.components source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.components) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.components))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
