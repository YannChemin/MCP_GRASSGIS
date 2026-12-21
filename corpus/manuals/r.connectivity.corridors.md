<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.connectivity.corridors*** - Compute corridors between habitat patches of an input-layer based on (cost) distance raster maps

## KEYWORDS

[raster](raster.html), [vector](topic_vector.html), [corridor](keywords.html#corridor), [cost distance](keywords.html#cost%20distance), [least cost paths](keywords.html#least%20cost%20paths)

## SYNOPSIS

<div id="name">

**r.connectivity.corridors**  

</div>

**r.connectivity.corridors --help**  

<div id="synopsis">

**r.connectivity.corridors** \[-**sdr**\] **input**=*Result from r.connectivity.network containing edge measures* **layer**=*string* \[**weights**=*Column names*\[,*Column names*,...\]\] \[**where**=*where (SQL statement)*\] **suffix**=*string* \[**corridor_tolerance**=*float*\] \[**cores**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Show edges selected by where-clause and exit

**-d**  
Assign distance values to corridors instead of connection ids and weights

**-r**  
Recalculate already computed corridors (default is only weight and summarize already existing corridor maps)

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

**input**=*Result from r.connectivity.network containing edge measures* **\[required\]**  
Name of input vector map

Name of the table containing edge measures from r.connectivity.network

**layer**=*string* **\[required\]**  
Layer number or name

layer containing patch geometries

Default: *1*

**weights**=*Column names\[,*Column names*,...\]*  
Column names separated by commas

**where**=*where (SQL statement)*  
WHERE conditions of SQL statement without 'where' keyword

where conditions of an SQL statement without 'where' keyword. (example: cf_mst_ud = 1 or cf_eb_ud \> 100)

**suffix**=*string* **\[required\]**  
Output suffix for corridor summary result

**corridor_tolerance**=*float*  
Tolerance for deviation from (cost) distance within corridors (in %)

Default: *0.0*

**cores**=*integer*  
cores used for multithreading (1 means no multithreading)

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#corridor-set-1:" class="toc">Corridor set 1:</a>
  - <a href="#corridor-set-2:" class="toc">Corridor set 2:</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

r.connectivity.corridors is the 3rd tool of the r.connectivity.\* toolset.

*r.connectivity.corridors* loops through the user-selected edges (**where** option) of the edge-measure output vector map from *r.connectivity.network* and computes the respective corridor(s).

Corridors are defined as all pixels that have a lower average cost distance from a pair of patches than the average cost distance between that pair. The user can add a tolerance for allowed deviation from cost distance within corridors in %, using the **corridor_tolerance** option.

*r.connectivity.corridors* can account for the importance of the corridors for the entire network by weighting them with regards to one or more network measures from *r.connectivity.network*, using the **weights** option.

Thus, *r.connectivity.corridors* produces two types of output, that are named according to a user defined **prefix** and **suffix**:

1.  a set of individual corridor raster maps (named: **prefix**\_corridor\_**edge_id**\_**weight**) and
2.  a summary over all computed corridors (named: **prefix**\_corridor\_**edge_id**\_**weight**\_sum\_**suffix**).

Finally, all individual corridors are being put together using *r.series*. In this step, the values of the cells in all corridor maps are summed up, which indicates the importance of an area (raster cell) for the network of the given patches (either the number of corridors a cell is part of, or other graph-theoretical measures for corridor importance).

## <span id="notes">NOTES</span>

Corridors are only computed for an undirected graph.

## <span id="example">EXAMPLE</span>

The following example is continued from and based on the example in *r.connectivity.network*!

In this example two alternative (or to some extent complementary) sets of corridors are calculated:

### <span id="corridor-set-1:">Corridor set 1:</span>

For the first set, corridors are only computed for the minimum spanning tree (in literature sometimes called the backbone of an ecological network). This is specified in the "where"-parameter. Edge betweenness values are used as weights, which represent the centrality of a connection (edge) in a network (and is therewith a measure of importance). The output is a set of corridor raster maps (named: "prefix" \_corridor\_ "edge_id" \_ "weight") and a summary over all computed corridors (named: "prefix" \_corridor\_ "edge_id" \_ "weight" \_sum\_ "suffix").

<div class="code">

    r.connectivity.corridors input=hws_connectivity_edge_measures layer=1 \
    weights=cd_eb_ud suffix=mst corridor_tolerance=0.05 where="cf_mst_ud>0" \
    cores=1

</div>

<div align="center" style="margin: 10px">

[<img src="r_connectivity_corridors_mst_eb.png" data-border="0" width="600" height="600" alt="Corridors computed for connections on the minimum spanning tree weighted by edge betweenness in the example above." />](r_connectivity_corridors_mst_eb.png)  
*Figure: Corridors computed for connections on the minimum spanning tree weighted by edge betweenness in the example above.*

</div>

### <span id="corridor-set-2:">Corridor set 2:</span>

For the second set, corridors are computed for all edges in the graph (network). This takes a little more time. Corridors are then weighted by the modeled, undirected (= in oth directions) flow of propagules ("cf_u").

<div class="code">

    r.connectivity.corridors input=hws_connectivity_edge_measures layer=1 \
    weights=cf_u suffix=all corridor_tolerance=0.05 \
    cores=1

</div>

<div align="center" style="margin: 10px">

[<img src="r_connectivity_corridors_cf_u_sum_all.png" data-border="0" width="600" height="600" alt="Corridors computed for all connections, weighted by potential flow of propagules." />](r_connectivity_corridors_cf_u_sum_all.png)  
*Figure: Corridors computed for all connections, weighted by potential flow of propagules.*

</div>

Users with a multi-processor computer (e.g. dual-core) may speed up corridor processing by setting cores \> 1 r.connectivity.corridors.  
Another means for speeding up processing would be to use integer weights (e.g. by converting edge betweenness to integer after multiplying with 10 to the power of the relevant number of digits). Then *r.reclass* is used in the script instead of *r.recode*.  
  
When all analysis is finished some cleanup may be appropriate, in order to save disk space:  

<div class="code">

    # Add the f-lag (-f) to the following two commands if you are sure you
    # want to delete all intermediate maps from r.connectivity.*.
    g.remove type=raster pattern=hws_connectivity_corridor_*
    g.remove type=raster pattern=hws_connectivity_patch_*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.connectivity.distance](r.connectivity.distance.html), [r.connectivity.network](r.connectivity.network.html)*

## <span id="author">AUTHOR</span>

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA)

## SOURCE CODE

Available at: [r.connectivity.corridors source code](https://github.com/OSGeo/grass-addons/tree/raster/r.connectivity/r.connectivity.corridors) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.connectivity/r.connectivity.corridors))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
