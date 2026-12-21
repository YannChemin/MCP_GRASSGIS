<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.salesman.opt*** - Creates a cycle connecting given nodes (Traveling salesman problem).  
Note that TSP is NP-hard, heuristic algorithm is used by this module and created cycle may be suboptimal

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [salesman](keywords.html#salesman)

## SYNOPSIS

<div id="name">

**v.net.salesman.opt**  

</div>

**v.net.salesman.opt --help**  

<div id="synopsis">

**v.net.salesman.opt** \[-**g**\] **input**=*name* **output**=*name* \[**type**=*string*\[,*string*,...\]\] \[**alayer**=*string*\] \[**nlayer**=*string*\] \[**afcolumn**=*string*\] \[**abcolumn**=*string*\] \[**sequence**=*name*\] **ccats**=*range* \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Use geodesic calculation for longitude-latitude locations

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

**type**=*string\[,*string*,...\]*  
Arc type

Options: *line, boundary*

Default: *line,boundary*

**alayer**=*string*  
Layer number or name

Arc layer

Default: *1*

**nlayer**=*string*  
Layer number or name

Node layer (used for cities)

Default: *2*

**afcolumn**=*string*  
Arc forward/both direction(s) cost column (number)

**abcolumn**=*string*  
EXPERIMENTAL: Arc backward direction cost column (number)

**sequence**=*name*  
Name for output file holding node sequence ("-" for stdout)

**ccats**=*range* **\[required\]**  
Category values

Categories of points ('cities') on nodes (layer is specified by nlayer)

**method**=*string*  
Optimization method

Options: *bs, ga*

**bs**: bootstrapping

**ga**: genetic algorithm

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#optimization" class="toc">Optimization</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.net.salesman.opt* estimates the optimal route to visit nodes on a vector network and optionally tries to improve the result.

Costs may be either line lengths, or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as length / speed = 10 km / (100 km/h) = 0.1 h. Supported are cost assignments for arcs, and also different costs for both directions of a vector line. For areas, costs will be calculated along boundary lines.

The input vector needs to be prepared with *v.net operation=connect* in order to connect points representing center nodes to the network.

Points specified by category must be exactly on network nodes, and the input vector map needs to be prepared with *v.net operation=connect*.

### <span id="optimization">Optimization</span>

For less than 10 nodes, the initial result is usually very close to the shortest possible tour and further optimization will have no effect.

*v.net.salesman.opt* uses the same heuristics like *v.net.salesman.opt* to find a good tour which is not necessarily the optimal tour. The tour can be optimized with two methods: bootstrapping and genetic algorithm (GA). The bootstrapping method removes a subtour from the tour and reinserts the nodes resulting in a shorter tour. This is applied on intermediate tours and the final tour.

The genetic algorithm first creates several initial tours. From these tours nearly identical toursare eliminated. The remaining tours are recombined to create new, better tours. All tours are now mutated. The sequence of Selection, Recombination, Mutation is repeated until there is no better solution. Finally, the best tour is optimized with bootstrapping.

## <span id="notes">NOTES</span>

Arcs can be closed using cost = -1.

## <span id="example">EXAMPLE</span>

Visiting all 167 schools (North Carolina):

<div class="code">

    # North Carolina

    # prepare network by connecting schools to streets
    v.net -c input=streets_wake points=schools_wake output=streets_schools \
      operation=connect alayer=1 nlayer=2 thresh=1000

    # verify data preparation
    v.category in=streets_schools op=report
    # type       count        min        max
    # point          6          1          6

    # find the shortest path
    v.net.salesman.opt in=streets_schools ccats=1-167 out=schools_tour

    # Resulting tour length: 551551.662

    # find the shortest path, optimize with genetic algorithm
    v.net.salesman.opt in=streets_schools ccats=1-167 out=schools_tour_ga method=ga

    # Resulting tour length: 521191.083
    # The original tour was 5.8% longer

    # find the shortest path, optimize with bootstrapping
    v.net.salesman.opt in=streets_schools ccats=1-167 out=schools_tour_bs method=bs

    # Resulting tour length: 510693.965
    # The original tour was 8.0% longer

</div>

## <span id="see-also">SEE ALSO</span>

*[d.path](https://grass.osgeo.org/grass-stable/manuals/d.path.html)*, *[v.net](https://grass.osgeo.org/grass-stable/manuals/v.net.html)*, *[v.net.alloc](https://grass.osgeo.org/grass-stable/manuals/v.net.alloc.html)*, *[v.net.iso](https://grass.osgeo.org/grass-stable/manuals/v.net.iso.html)*, *[v.net.path](https://grass.osgeo.org/grass-stable/manuals/v.net.path.html)*, *[v.net.steiner](https://grass.osgeo.org/grass-stable/manuals/v.net.steiner.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
Markus Metz  
Documentation: Markus Neteler, Markus Metz

## SOURCE CODE

Available at: [v.net.salesman.opt source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.net.salesman.opt) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.net.salesman.opt))

Latest change: Thursday Mar 12 20:25:38 2026 in commit: f4d3298ce9c6a0f19819fd574945c52c2e0897be

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
