<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.connectivity*** - Computes vertex connectivity between two sets of nodes in the network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [connectivity](keywords.html#connectivity)

## SYNOPSIS

<div id="name">

**v.net.connectivity**  

</div>

**v.net.connectivity --help**  

<div id="synopsis">

**v.net.connectivity** **input**=*name* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] \[**arc_column**=*name*\] \[**arc_backward_column**=*name*\] **output**=*name* \[**node_column**=*name*\] \[**set1_cats**=*range*\] \[**set1_where**=*sql_query*\] \[**set2_cats**=*range*\] \[**set2_where**=*sql_query*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output vector map

**node_column**=*name*  
Node cost column (number)

**set1_cats**=*range*  
Set1 category values

Example: 1,3,7-9,13

**set1_where**=*sql_query*  
Set1 WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**set2_cats**=*range*  
Category values

Set2 category values

**set2_where**=*sql_query*  
Set2 WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.net.connectivity* computes vertex connectivity between two sets, i.e. the minimum number of vertices whose removal would separate two given sets.

## <span id="notes">NOTES</span>

Two sets (*set1* and *set2*) are specified by respective **layer**, **where** and **cats** parameters. Similarly to [v.net.flow](v.net.flow.html) module, capacities of nodes can be given by **node_column** option. *v.net.connectivity* finds the set of nodes of minimum total capacitiy separating the two given sets and outputs map containing points on the positions of these nodes. Default capacity, which is used when no column is specified, is one.

## <span id="example">EXAMPLE</span>

The following command finds the minimum number of intersections separating roads on the left bank from roads on the right bank.

<div class="code">

    v.net.connectivity input=roads output=roads_conn set1_where="bank=left" \
          set2_where="bank=right"

</div>

<div class="code">

    v.net.connectivity input=airtraffic output=connectivity \
          set1_where="name=JFK" set2_where="name=Heathrow" node_column=capacity

</div>

## <span id="see-also">SEE ALSO</span>

*[v.net](v.net.html), [v.net.flow](v.net.flow.html), [v.net.bridge](v.net.bridge.html)*

## <span id="authors">AUTHORS</span>

Daniel Bundala, Google Summer of Code 2009, Student  
Wolf Bergenheim, Mentor

## SOURCE CODE

Available at: [v.net.connectivity source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.connectivity) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.connectivity))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
