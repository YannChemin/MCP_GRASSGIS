<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.centrality*** - Computes degree, centrality, betweenness, closeness and eigenvector centrality measures in the network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [centrality measures](keywords.html#centrality%20measures)

## SYNOPSIS

<div id="name">

**v.net.centrality**  

</div>

**v.net.centrality --help**  

<div id="synopsis">

**v.net.centrality** \[-**ga**\] **input**=*name* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] **output**=*name* \[**cats**=*range*\] \[**where**=*sql_query*\] \[**arc_column**=*name*\] \[**arc_backward_column**=*name*\] \[**node_column**=*string*\] \[**degree**=*name*\] \[**closeness**=*name*\] \[**betweenness**=*name*\] \[**eigenvector**=*name*\] \[**iterations**=*integer*\] \[**error**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Use geodesic calculation for longitude-latitude projects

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

**output**=*name* **\[required\]**  
Name for output vector map

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**arc_column**=*name*  
Arc forward/both direction(s) cost column (number)

**arc_backward_column**=*name*  
Arc backward direction cost column (number)

**node_column**=*string*  
Node cost column (number)

**degree**=*name*  
Name of degree centrality column

**closeness**=*name*  
Name of closeness centrality column

**betweenness**=*name*  
Name of betweenness centrality column

**eigenvector**=*name*  
Name of eigenvector centrality column

**iterations**=*integer*  
Maximum number of iterations to compute eigenvector centrality

Default: *1000*

**error**=*float*  
Cumulative error tolerance for eigenvector centrality

Default: *0.1*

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

*v.net.centrality* computes degree, closeness, betweenness and eigenvector centrality measures.

## <span id="notes">NOTES</span>

The module computes various centrality measures for each node and stores them in the given columns of an attribute table, which is created and linked to the output map. For the description of these, please check the following [wikipedia article](https://en.wikipedia.org/wiki/Centrality). If the column name is not given for a measure then that measure is not computed. If **-a** flag is set then points are added on nodes without points. Also, the points for which the output is computed can be specified by **cats**, **layer** and **where** parameters. However, if any of these parameters is present then **-a** flag is ignored and no new points are added.  
Betweenness measure is not normalised. In order to get the normalised values (between 0 and 1), each number needs to be divided by *N choose 2=N\*(N-1)/2* where N is the number of nodes in the connected component. Computation of eigenvector measure terminates if the given number of iterations is reached or the cumulative *squared* error between the successive iterations is less than **error**.

## <span id="examples">EXAMPLES</span>

Compute closeness and betweenness centrality measures for each node and produce a map containing not only points already present in the input map but a map with point on every node.

<div class="code">

    v.net.centrality input=roads output=roads_cent closeness=closeness \
          betweenness=betweenness -a

</div>

## <span id="see-also">SEE ALSO</span>

*[v.net](v.net.html), [v.generalize](v.generalize.html)*

## <span id="authors">AUTHORS</span>

Daniel Bundala, Google Summer of Code 2009, Student  
Wolf Bergenheim, Mentor

## SOURCE CODE

Available at: [v.net.centrality source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.centrality) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.centrality))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
