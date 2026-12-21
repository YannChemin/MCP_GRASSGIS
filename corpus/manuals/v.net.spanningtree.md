<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.spanningtree*** - Computes minimum spanning tree for the network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [spanning tree](keywords.html#spanning%20tree)

## SYNOPSIS

<div id="name">

**v.net.spanningtree**  

</div>

**v.net.spanningtree --help**  

<div id="synopsis">

**v.net.spanningtree** \[-**g**\] **input**=*name* **output**=*name* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] \[**arc_column**=*name*\] \[**node_column**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Use geodesic calculation for longitude-latitude projects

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

**node_column**=*name*  
Node cost column (number)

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

*v.net.spanningtree* finds the minimum spanning tree in a network.

## <span id="notes">NOTES</span>

A spanning tree is a minimum cost subnetwork connecting all nodes in an undirected network (same forward and backward costs). If a network is disconnected then the module computes the minimum spanning tree for each (weakly) connected component. So, strictly speaking, *v.net.spanningtree* does not compute spanning tree but a spanning forest. As the name suggests, a spanning tree is a tree. That is, it contains no cycles and if a component has N nodes then the tree has N-1 edges connecting all nodes. **Accol** is used to specify the costs of the edges. The **output** consists of the edges in the spanning tree.

## <span id="examples">EXAMPLES</span>

Find cheapest set of pipelines connecting all nodes.

<div class="code">

    v.net.spanningtree input=projected_pipelines output=spanningtree accol=cost

</div>

## <span id="see-also">SEE ALSO</span>

*[v.net](v.net.html), [v.net.steiner](v.net.steiner.html)*

## <span id="authors">AUTHORS</span>

Daniel Bundala, Google Summer of Code 2009, Student  
Wolf Bergenheim, Mentor

## SOURCE CODE

Available at: [v.net.spanningtree source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.spanningtree) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.spanningcommits))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
