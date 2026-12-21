<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.grow.distance*** - Generates a raster map containing distances to nearest raster features and/or the value of the nearest non-null cell.

## KEYWORDS

[raster](raster.html), [distance](topic_distance.html), [proximity](keywords.html#proximity)

## SYNOPSIS

<div id="name">

**r.grow.distance**  

</div>

**r.grow.distance --help**  

<div id="synopsis">

**r.grow.distance** \[-**mn**\] **input**=*name* \[**distance**=*name*\] \[**value**=*name*\] \[**metric**=*string*\] \[**minimum_distance**=*float*\] \[**maximum_distance**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Output distances in meters instead of map units

**-n**  
Calculate distance to nearest NULL cell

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
Name of input raster map

**distance**=*name*  
Name for distance output raster map

**value**=*name*  
Name for value output raster map

**metric**=*string*  
Metric

Options: *euclidean, squared, maximum, manhattan, geodesic*

Default: *euclidean*

**minimum_distance**=*float*  
Minimum distance threshold

**maximum_distance**=*float*  
Maximum distance threshold

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#distance-from-the-streams-network" class="toc">Distance from the streams network</a>
  - <a href="#distance-from-sea-in-meters-in-latitude-longitude-crs" class="toc">Distance from sea in meters in latitude-longitude CRS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.grow.distance* generates raster maps representing the distance to the nearest non-null cell in the input map and/or the value of the nearest non-null cell.

## <span id="notes">NOTES</span>

The flag **-n** calculates the respective pixel distances to the nearest NULL cell.

The user has the option of specifying five different metrics which control the geometry in which grown cells are created, (controlled by the **metric** parameter): *Euclidean*, *Squared*, *Manhattan*, *Maximum*, and *Geodesic*.

The *Euclidean distance* or *Euclidean metric* is the "ordinary" distance between two points that one would measure with a ruler, which can be proven by repeated application of the Pythagorean theorem. The formula is given by:

<div class="code">

    d(dx,dy) = sqrt(dx^2 + dy^2)

</div>

Cells grown using this metric would form isolines of distance that are circular from a given point, with the distance given by the **radius**.

The *Squared* metric is the *Euclidean* distance squared, i.e. it simply omits the square-root calculation. This may be faster, and is sufficient if only relative values are required.

The *Manhattan metric*, or *Taxicab geometry*, is a form of geometry in which the usual metric of Euclidean geometry is replaced by a new metric in which the distance between two points is the sum of the (absolute) differences of their coordinates. The name alludes to the grid layout of most streets on the island of Manhattan, which causes the shortest path a car could take between two points in the city to have length equal to the points' distance in taxicab geometry. The formula is given by:

<div class="code">

    d(dx,dy) = abs(dx) + abs(dy)

</div>

where cells grown using this metric would form isolines of distance that are rhombus-shaped from a given point.

The *Maximum metric* is given by the formula

<div class="code">

    d(dx,dy) = max(abs(dx),abs(dy))

</div>

where the isolines of distance from a point are squares.

The *Geodesic metric* is calculated as geodesic distance, to be used only in latitude-longitude coordinate reference system. It is recommended to use it along with the *-m* flag in order to output distances in meters instead of map units.

If **minimum_distance** is given, all cells with a distance smaller than **minimum_distance** will be set to NULL.

If **maximum_distance** is given, all cells with a distance larger than **maximum_distance** will be set to NULL. The resultant output is equivalent to a buffer.

If both **minimum_distance** and **maximum_distance** are given, the result will be similar to a doughnut, a restricted belt for a given distance range. All cells outside this distance range will be set to NULL.

## <span id="examples">EXAMPLES</span>

### <span id="distance-from-the-streams-network">Distance from the streams network</span>

North Carolina sample dataset:

<div class="code">

    g.region raster=streams_derived -p
    r.grow.distance input=streams_derived distance=dist_from_streams
    r.colors map=dist_from_streams color=rainbow

</div>

<div align="center" style="margin: 10px">

<img src="r_grow_distance.png" data-border="0" />  
*Euclidean distance from the streams network in meters (map subset)*

</div>

<div align="center" style="margin: 10px">

<img src="r_grow_distance_zoom.png" data-border="0" />  
*Euclidean distance from the streams network in meters (detail, numbers shown with d.rast.num)*

</div>

### <span id="distance-from-sea-in-meters-in-latitude-longitude-crs">Distance from sea in meters in latitude-longitude CRS</span>

<div class="code">

    g.region raster=sea -p
    r.grow.distance -m input=sea distance=dist_from_sea_geodetic metric=geodesic
    r.colors map=dist_from_sea_geodetic color=rainbow

</div>

<img src="r_grow_distance_sea.png" data-border="1" />  
*Geodesic distances to sea in meters*

## <span id="see-also">SEE ALSO</span>

*[r.grow](r.grow.html), [r.distance](r.distance.html), [r.buffer](r.buffer.html), [r.cost](r.cost.html), [r.patch](r.patch.html)*

*[Wikipedia Entry: Euclidean Metric](https://en.wikipedia.org/wiki/Euclidean_metric)  
[Wikipedia Entry: Manhattan Metric](https://en.wikipedia.org/wiki/Manhattan_metric)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.grow.distance source code](https://github.com/OSGeo/grass/tree/main/raster/r.grow.distance) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.grow.distance))

Latest change: Saturday Nov 21 20:09:20 2026 in commit: 2087578c80be0763e74c4e71e0b43aea11562649

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
