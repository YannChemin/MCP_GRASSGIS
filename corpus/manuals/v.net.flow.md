<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.flow*** - Computes the maximum flow between two sets of nodes in the network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [flow](keywords.html#flow)

## SYNOPSIS

<div id="name">

**v.net.flow**  

</div>

**v.net.flow --help**  

<div id="synopsis">

**v.net.flow** **input**=*name* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] **output**=*name* **cut**=*name* \[**arc_column**=*name*\] \[**arc_backward_column**=*name*\] \[**node_column**=*name*\] \[**source_cats**=*range*\] \[**source_where**=*sql_query*\] \[**sink_cats**=*range*\] \[**sink_where**=*sql_query*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output vector map

**cut**=*name* **\[required\]**  
Name for output vector map containing a minimum cut

**arc_column**=*name*  
Arc forward/both direction(s) cost column (number)

**arc_backward_column**=*name*  
Arc backward direction cost column (number)

**node_column**=*name*  
Node cost column (number)

**source_cats**=*range*  
Source category values

Example: 1,3,7-9,13

**source_where**=*sql_query*  
Source WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**sink_cats**=*range*  
Sink category values

Example: 1,3,7-9,13

**sink_where**=*sql_query*  
Sink WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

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

*v.net.flow* computes the maximum flow and minimum cut between two sets of nodes.

## <span id="notes">NOTES</span>

The two sets of nodes are called *sources* and *sink* and *v.net.flow* finds the maximum flow from the former to the latter ones. Edge capacities can be specified by **arc_column** for forward direction and **arc_backward_column** for backward direction. If the latter parameter is omitted then the same capacity is used in either direction. The sets are given by the respective **cats**, **layer** and **where** parameters. Maximum flow corresponds to the maximum amount of water possibly flowing through the network preserving the capacity constraints and minimum cut to the set of edges of minimum total capacity completely separating sources from sinks. The cut produced by this module corresponds to the first fully saturated edges from sources to sinks. An attribute table containing the flow information is linked to the **output** map. The table consists of two columns: *cat* and *flow* and stores the flow along each line. Negative flow means that "water" is flowing in the backward direction. **Cut** map contains the edges in the minimum cut.  
A famous [result](https://en.wikipedia.org/wiki/Max-flow_min-cut_theorem) says that the total amount of water flowing is equal to the minimum cut.

## <span id="examples">EXAMPLES</span>

Find maximum flow from factories to stores using SPEED for the capacities.

<div class="code">

    v.net.flow input=roads output=roads_flow cut=roads_cut arc_column=SPEED \
               source_where="type=factory" sink_where="type=store"

</div>

If all the capacties are one then the minimum cut corresponds to the minimum number of edges separating sources from sinks.

<div class="code">

    v.net.flow input=network output=flow cut=cut arc_column=ones \
               source_cats=1-10 sink_cats=100-100

</div>

## <span id="see-also">SEE ALSO</span>

*[v.net](v.net.html), [v.net.connectivity](v.net.connectivity.html)*

## <span id="authors">AUTHORS</span>

Daniel Bundala, Google Summer of Code 2009, Student  
Wolf Bergenheim, Mentor

## SOURCE CODE

Available at: [v.net.flow source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.flow) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.flow))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
