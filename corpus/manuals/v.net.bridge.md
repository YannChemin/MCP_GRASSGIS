<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.bridge*** - Computes bridges and articulation points in the network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [articulation points](keywords.html#articulation%20points)

## SYNOPSIS

<div id="name">

**v.net.bridge**  

</div>

**v.net.bridge --help**  

<div id="synopsis">

**v.net.bridge** **input**=*name* **output**=*name* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] \[**arc_column**=*name*\] \[**arc_backward_column**=*name*\] \[**node_column**=*string*\] **method**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**method**=*string* **\[required\]**  
Feature type

Options: *bridge, articulation*

**bridge**: Finds bridges

**articulation**: Finds articulation points

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.net.bridge* finds bridges and articulation points in a network.

## <span id="notes">NOTES</span>

Bridge in a network is an edge/line whose removal would disconnect the (sub-)network. A node is an articulation point if its removal would disconnect the (sub-)network. For more information and formal definitions check the wikipedia entries: [bridge](https://en.wikipedia.org/wiki/Bridge_%28graph_theory%29) and [articulation point](https://en.wikipedia.org/wiki/Cut_vertex).

The output of the module contains the selected features. For **method=bridge**, lines corresponding to bridges are copied from the input map to the output map. On the other hand, for **method=articulation**, points are created on the positions of articulation points.

  
In GRASS, *line* is not always a single line segment. It might be, and often is, a sequence of line segments between two intersections. Also, articulation point is a standard graph theoretic terminology which is slightly misleading in GRASS. An articulation point in graph theory is an articulation *node* in GRASS terminology.

## <span id="see-also">SEE ALSO</span>

*[v.net](v.net.html), [v.category](v.category.html)*

## <span id="authors">AUTHORS</span>

Daniel Bundala, Google Summer of Code 2009, Student  
Wolf Bergenheim, Mentor

## SOURCE CODE

Available at: [v.net.bridge source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.bridge) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.bridge))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
