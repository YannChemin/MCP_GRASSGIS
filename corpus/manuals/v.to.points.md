<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.to.points*** - Creates points along input lines in new vector map with 2 layers.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [3D](keywords.html#3D), [line](keywords.html#line), [node](keywords.html#node), [vertex](keywords.html#vertex), [point](keywords.html#point)

## SYNOPSIS

<div id="name">

**v.to.points**  

</div>

**v.to.points --help**  

<div id="synopsis">

**v.to.points** \[-**iprt**\] **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**use**=*string*\] \[**dmax**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Interpolate points between line vertices (only for use=vertex)

**-p**  
Use dmax as percentage of line length

**-r**  
Start from the end node

**-t**  
Do not create attribute table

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
Line layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area, face, kernel*

Default: *point,line,boundary,centroid,face*

**output**=*name* **\[required\]**  
Name for output vector map

**use**=*string*  
Use line nodes (start/end) or vertices only

Options: *node, start, end, vertex*

**dmax**=*float*  
Maximum distance between points in map units or percentage with -p

Default: *100*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#points-along-the-input-lines" class="toc">Points along the input lines</a>
  - <a href="#extract-nodes-as-points" class="toc">Extract nodes as points</a>
  - <a href="#extract-starting/ending-nodes-as-points" class="toc">Extract starting/ending nodes as points</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.to.points* creates points along input 2D or 3D lines, boundaries and faces. Point features including centroids and kernels are copied from input vector map to the output. For details see notes about **type** parameter.

The output is a vector map with 2 layers. Layer 1 holds the category of the input features; all points created along the same line have the same category, equal to the category of that line. In layer 2 each point has its unique category; other attributes stored in layer 2 are *lcat* - the category of the input line and *along* - the distance from line's start.

By default only features with category are processed, see **layer** parameter for details.

## <span id="notes">NOTES</span>

The **dmax** parameter is the maximum limit but not an exact distance. To place points with exact distance from the beginning of the vector line the user should use *[v.segment](v.segment.html)*.

Set **layer** to -1 to process features from all layers including features without category. Features will be assigned new unique categories at layer 1. Option **layer=-1** should be used to convert boundaries, as in most of cases boundaries lack category values.

The **type** parameter is used to control which input vector geometry types to convert into points. Some caveats to consider about this parameter:

- Points and centroids can be considered as "lines" with only one node. Consequently, the result of selecting *point* or *centroid* as the type parameter is that all points/centroids get written into the output vector map. The original category numbers of the input points/centroids get written to the '*lcat*' attribute in layer 2 of the output vector map. All values for *along* are zero in the output vector map, as only point geometry was used for input (there is no linear distance to calculate *along*, as each point/centroid is the start *and* end of its own "line").
- Boundaries are treated as lines, with points getting interpolated along the boundary perimeter according to **dmax**. If two adjoining polygons share a topological boundary, the boundary only gets converted to points once.
- If the **type** parameter is set to *area*, the boundary of each area is converted to points *regardless* of whether or not there is a topological boundary between adjacent areas. In other words, the common boundary of two adjoining areas, for example, gets converted to points twice. The centroid is not converted to a point in the output vector for *type=area*.

The **use=vertex** option is used to digitize points that fall on the line's vertices *only*. Parameter **dmax** is ignored in this case. Similarly to **use=node** when only line's node are used. To filter only starting/ending nodes use **use=start/end**.

If the **-i** flag is used in conjunction with the **use=vertex** option, *v.to.points* will digitize points on the line vertices, as well as interpolate points between line vertices using **dmax** as the maximum allowable spacing.

Use the **-p** flag to treat **dmax** as a percentage of each line length. For example, to get points created for the beginning, middle and end only, use the **-p** flag and set **dmax** so that:

<div class="code">

     50 < dmax <= 100

</div>

Hence, if **dmax** is between 0.5x and 1.0x the line length, you will always get points created at exactly the beginning, middle and end of the input line.

Use the **-r** flag to create points starting from the end node.

## <span id="examples">EXAMPLES</span>

### <span id="points-along-the-input-lines">Points along the input lines</span>

In this example, the 'railroads' vector lines map of the North Carolina sample dataset is used to create points along the input lines:

<div class="code">

    # The North Carolina data are metric.
    # 200m distance for points (maximum limit but not an exact distance)
    v.to.points input=railroads output=railroads_points dmax=200

    # verify the two layers in the resulting map
    v.category input=railroads_points option=report

    # vector info
    v.info map=railroads_points

</div>

### <span id="extract-nodes-as-points">Extract nodes as points</span>

<div class="code">

    v.to.points input=railroads output=railroads_nodes use=node

</div>

### <span id="extract-starting/ending-nodes-as-points">Extract starting/ending nodes as points</span>

<div class="code">

    v.to.points input=railroads output=railroads_start use=start

    v.to.points input=railroads output=railroads_end use=end

</div>

## <span id="see-also">SEE ALSO</span>

*[v.segment](v.segment.html), [v.split](v.split.html), [v.to.rast](v.to.rast.html), [v.to.db](v.to.db.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek  
Updated to GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.to.points source code](https://github.com/OSGeo/grass/tree/main/vector/v.to.points) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.to.points))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
