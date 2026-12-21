<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.grow*** - Generates a raster map layer with contiguous areas grown by one cell.

## KEYWORDS

[raster](raster.html), [distance](topic_distance.html), [proximity](keywords.html#proximity)

## SYNOPSIS

<div id="name">

**r.grow**  

</div>

**r.grow --help**  

<div id="synopsis">

**r.grow** \[-**m**\] **input**=*name* **output**=*name* \[**radius**=*float*\] \[**metric**=*string*\] \[**old**=*integer*\] \[**new**=*integer*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Radius is in map units rather than cells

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

**output**=*name* **\[required\]**  
Name for output raster map

**radius**=*float*  
Radius of buffer in raster cells

Default: *1.01*

**metric**=*string*  
Metric

Options: *euclidean, maximum, manhattan*

Default: *euclidean*

**old**=*integer*  
Value to write for input cells which are non-NULL (-1 =\> NULL)

**new**=*integer*  
Value to write for "grown" cells

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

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

*r.grow* adds cells around the perimeters of all areas in a user-specified raster map layer and stores the output in a new raster map layer. The user can use it to grow by one or more than one cell (by varying the size of the **radius** parameter), or like *r.buffer*, but with the option of preserving the original cells (similar to combining *r.buffer* and *r.patch*).

If **radius** is negative,*r.grow* shrinks areas by removing cells around the perimeters of all areas.

## <span id="notes">NOTES</span>

The user has the option of specifying three different metrics which control the geometry in which grown cells are created, (controlled by the **metric** parameter): *Euclidean*, *Manhattan*, and *Maximum*.

The *Euclidean distance* or *Euclidean metric* is the "ordinary" distance between two points that one would measure with a ruler, which can be proven by repeated application of the Pythagorean theorem. The formula is given by:

<div class="code">

    d(dx,dy) = sqrt(dx^2 + dy^2)

</div>

Cells grown using this metric would form isolines of distance that are circular from a given point, with the distance given by the **radius**.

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

If there are two cells which are equal candidates to grow into an empty space, *r.grow* will choose the northernmost candidate; if there are multiple candidates with the same northing, the westernmost is chosen.

## <span id="example">EXAMPLE</span>

In this example, the lakes map in the North Carolina sample dataset is buffered:

<div class="code">

    g.region raster=lakes -p
    # the lake raster map pixel resolution is 10m
    r.grow input=lakes output=lakes_grown_100m radius=10

</div>

Shrinking instead of growing:

<div class="code">

    g.region raster=lakes -p
    # the lake raster map pixel resolution is 10m
    r.grow input=lakes output=lakes_shrunk_100m radius=-10

</div>

## <span id="see-also">SEE ALSO</span>

*[r.buffer](r.buffer.html), [r.grow.distance](r.grow.distance.html), [r.patch](r.patch.html)*

*[Wikipedia Entry: Euclidean Metric](https://en.wikipedia.org/wiki/Euclidean_metric)*  
*[Wikipedia Entry: Manhattan Metric](https://en.wikipedia.org/wiki/Manhattan_metric)*

## <span id="authors">AUTHORS</span>

Marjorie Larson, U.S. Army Construction Engineering Research Laboratory

Glynn Clements

## SOURCE CODE

Available at: [r.grow source code](https://github.com/OSGeo/grass/tree/main/scripts/r.grow) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.grow))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
