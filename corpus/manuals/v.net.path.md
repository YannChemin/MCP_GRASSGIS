<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.net.path*** - Finds shortest path on vector network.

## KEYWORDS

[vector](vector.html), [network](topic_network.html), [shortest path](keywords.html#shortest%20path)

## SYNOPSIS

<div id="name">

**v.net.path**  

</div>

**v.net.path --help**  

<div id="synopsis">

**v.net.path** \[-**tgs**\] **input**=*name* **output**=*name* **arc_layer**=*string* **arc_type**=*string*\[,*string*,...\] **node_layer**=*string* \[**file**=*name*\] \[**arc_column**=*string*\] \[**arc_backward_column**=*string*\] \[**node_column**=*string*\] \[**dmax**=*float*\] \[**turn_layer**=*string*\] \[**turn_cat_layer**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Use turntable

**-g**  
Use geodesic calculation for longitude-latitude projects

**-s**  
Write output as original input segments, not each path as one line.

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

**arc_layer**=*string* **\[required\]**  
Arc layer

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**arc_type**=*string\[,*string*,...\]* **\[required\]**  
Arc type

Input feature type

Options: *line, boundary*

Default: *line,boundary*

**node_layer**=*string* **\[required\]**  
Node layer

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *2*

**file**=*name*  
Name of file containing start and end points. If not given, read from stdin

**arc_column**=*string*  
Arc forward/both direction(s) cost column (number)

**arc_backward_column**=*string*  
Arc backward direction cost column (number)

**node_column**=*string*  
Node cost column (number)

**dmax**=*float*  
Maximum distance to the network

If start/end are given as coordinates. If start/end point is outside this threshold, the path is not found and error message is printed. To speed up the process, keep this value as low as possible.

Default: *1000*

**turn_layer**=*string*  
Layer with turntable

Relevant only with -t flag

Default: *3*

**turn_cat_layer**=*string*  
Layer with unique categories used in turntable

Relevant only with -t flag

Default: *4*

</div>

<div class="toc">

#### Table of contents

<a href="#description" class="toc">DESCRIPTION</a>

<a href="#notes" class="toc">NOTES</a>

<a href="#example" class="toc">EXAMPLE</a>

<a href="#see-also" class="toc">SEE ALSO</a>

<a href="#authors" class="toc">AUTHORS</a>

- <a href="#turns-support" class="toc">TURNS SUPPORT</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.net.path* determines least costly, e.g. shortest or fastest path(s) on a vector network.

Costs may be either line lengths, or attributes saved in a database table. These attribute values are taken as costs of whole segments, not as costs to traverse a length unit (e.g. meter) of the segment. For example, if the speed limit is 100 km / h, the cost to traverse a 10 km long road segment must be calculated as

<div class="code">

    length / speed = 10 km / (100 km/h) = 0.1 h.

</div>

Supported are cost assignments for both arcs and nodes, and also different costs for both directions of a vector line. For areas, costs will be calculated along boundary lines.

The input vector needs to be prepared with `v.net operation=connect` in order to connect points representing center nodes to the network.

Nodes and arcs can be closed using `cost = -1`.

Least cost paths are written to the output vector map with an attached attribute table.

Nodes can be

- piped into the program from file or from stdin, or
- defined in the graphical user interface ("enter values interactively").

The syntax is as follows:

<div class="code">

    id start_point_category end_point_category

</div>

(Example: 1 1 2)

or

<div class="code">

    id start_point_x start_point_y end_point_x end_point_y

</div>

Points specified by category must be exactly on network nodes, and the input vector map needs to be prepared with `v.net operation=connect`.

When specifying coordinates, the next network node to a given coordinate pair is used.

The attribute table will contain the following attributes:

- `cat` - path unique category assigned by module
- `id` - path id (read from input)
- `fcat` - from point category
- `tcat` - to point category
- `sp` - result status:
  - 0 - OK, path found
  - 1 - node is not reachable
  - 2 - point of given category does not exist
- `cost` - travelling costs (on the network, not to/from network)
- `fdist` - the distance from first point to the network
- `tdist` - the distance from the network to second point

Application of flag **-t** enables a turntable support. This flag requires additional parameters **turn_layer** and **turn_cat_layer** that are otherwise ignored. The turntable allows to model e.g. traffic code, where some turns may be prohibited. This means that the input layer is expanded by turntable with costs of every possible turn on any possible node (intersection) in both directions. Turntable can be created by the *[v.net](v.net.html)* module. For more information about turns in the vector network analyses see [wiki page](https://grasswiki.osgeo.org/wiki/Turns_in_the_vector_network_analysis).

## <span id="notes">NOTES</span>

Nodes and arcs can be closed using `cost = -1`.

If the cost columns **arc_column**, **arc_backward_column** and **node_column** are not specified, the length of network segments is measured and zero costs are assumed for nodes.

When using attributes, the length of segments is not used. To get accurate results, the line length must be taken into account when assigning costs as attributes. For example, to get the *fastest path*, the columns 'max_speed' and 'length' are required. The correct fastest path can then be found by specifying `arc_column=length/max_speed`. If not yet existing, the column containing the line length ("length") has to added to the attributes table using *[v.to.db](v.to.db.html)*.

## <span id="example">EXAMPLE</span>

Shortest (red) and fastest (blue) path between two digitized nodes (Spearfish):

<img src="vnetpath.png" data-border="1" alt="v.net.path example" />

<div class="code">

    # Spearfish

    echo "1|601955.1|4916944.9|start
    2|594385.6|4921565.2|end" | v.in.ascii in=- cat=1 x=2 y=3 out=startend col="cat integer, \
                             east double precision, north double precision, label varchar(6)"

    v.db.select startend

    g.copy vect=roads,myroads

    # create lines map connecting points to network
    v.net myroads points=startend out=myroads_net op=connect thresh=500 arc_layer=1 node_layer=2

    # set up costs

    # create unique categories for each road in layer 3
    v.category in=myroads_net out=myroads_net_time opt=add cat=1 layer=3 type=line

    # add new table for layer 3
    v.db.addtable myroads_net_time layer=3 col="cat integer,label varchar(43),length double precision,speed double precision,cost double precision,bcost double precision"

    # copy road type to layer 3
    v.to.db myroads_net_time layer=3 qlayer=1 opt=query qcolumn=label columns=label

    # upload road length in miles
    v.to.db myroads_net_time layer=3 type=line option=length col=length unit=miles

    # set speed limits in miles / hour
    v.db.update myroads_net_time layer=3 col=speed val="5.0"
    v.db.update myroads_net_time layer=3 col=speed val="75.0" where="label='interstate'"
    v.db.update myroads_net_time layer=3 col=speed val="75.0" where="label='primary highway, hard surface'"
    v.db.update myroads_net_time layer=3 col=speed val="50.0" where="label='secondary highway, hard surface'"
    v.db.update myroads_net_time layer=3 col=speed val="25.0" where="label='light-duty road, improved surface'"
    v.db.update myroads_net_time layer=3 col=speed val="5.0" where="label='unimproved road'"

    # define traveling costs as traveling time in minutes:

    # set forward costs
    v.db.update myroads_net_time layer=3 col=cost val="length / speed * 60"
    # set backward costs
    v.db.update myroads_net_time layer=3 col=bcost val="length / speed * 60"

    # ... the 'start' and 'end' nodes have category number 1 and 2

    # Shortest path: ID as first number, then cat1 and cat2
    echo "1 1 2" | v.net.path myroads_net_time arc_layer=3 node_layer=2 out=mypath

    # Fastest path: ID as first number, then cat1 and cat2
    echo "1 1 2" | v.net.path myroads_net_time arc_layer=3 node_layer=2 arc_column=cost arc_backward_column=bcost out=mypath_time

</div>

To display the result, run for example:

<div class="code">

    g.region vector=myroads_net
    d.mon x0
    d.vect myroads_net
    # show shortest path
    d.vect mypath col=red width=2
    # show fastest path
    d.vect mypath_time col=blue width=2

    # start and end point
    d.vect myroads_net icon=basic/triangle fcol=green size=12 layer=2
    d.font font=Vera
    d.vect startend disp=cat type=point lsize=14 layer=2

</div>

## <span id="see-also">SEE ALSO</span>

*[d.path](d.path.html), [v.net](v.net.html), [v.net.alloc](v.net.alloc.html), [v.net.iso](v.net.iso.html), [v.net.salesman](v.net.salesman.html), [v.net.steiner](v.net.steiner.html), [v.to.db](v.to.db.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
Documentation: Markus Neteler, Markus Metz

### <span id="turns-support">TURNS SUPPORT</span>

The turns support was implemnented as part of GRASS GIS turns cost project at Czech Technical University in Prague, Czech Republic.

Implementation: Stepan Turek  
Documentation: Lukas Bocan, Eliska Kyzlikova, Viera Bejdova  
Mentor: Martin Landa

## SOURCE CODE

Available at: [v.net.path source code](https://github.com/OSGeo/grass/tree/main/vector/v.net.path) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.net.path))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
