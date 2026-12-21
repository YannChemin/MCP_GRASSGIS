<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.distance*** - Locates the closest points between objects in two raster maps.

## KEYWORDS

[raster](raster.html), [distance](topic_distance.html)

## SYNOPSIS

<div id="name">

**r.distance**  

</div>

**r.distance --help**  

<div id="synopsis">

**r.distance** \[-**lon**\] **map**=*name1,name2*\[,*name1,name2*,...\] \[**separator**=*character*\] \[**sort**=*string*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Include category labels in the output

**-o**  
Report zero distance if rasters are overlapping

**-n**  
Report null objects as \*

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

**map**=*name1,name2\[,*name1,name2*,...\]* **\[required\]**  
Name of two input raster maps for computing inter-class distances

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

**sort**=*string*  
Sort output by distance

Default: sorted by categories

Options: *asc, desc*

**asc**: Sort by distance in ascending order

**desc**: Sort by distance in descending order

**format**=*name* **\[required\]**  
Output format

Options: *plain, csv, json*

Default: *plain*

**plain**: Human readable text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#flags" class="toc">Flags</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.distance* locates the closest points between "objects" in two raster maps. An "object" is defined as all the grid cells that have the same category number, and closest means having the shortest "straight-line" distance. The cell centers are considered for the distance calculation (two adjacent grid cells have the distance between their cell centers).

The output is an ascii list, one line per pair of objects, in the following form:

<div class="code">

    cat1:cat2:distance:east1:north1:east2:north2

</div>

**cat1**  
Category number from map1

**cat2**  
Category number from map2

**distance**  
The distance in meters between "cat1" and "cat2"

**east1,north1**  
The coordinates of the grid cell "cat1" which is closest to "cat2"

**east2,north2**  
The coordinates of the grid cell "cat2" which is closest to "cat1"

### <span id="flags">Flags</span>

**-l** The -l flag outputs the category labels of the matched raster objects at the beginning of the line, if they exist.

**-o** The -o flag reports zero distance if the input rasters are overlapping.

## <span id="notes">NOTES</span>

The output format lends itself to filtering. For example, to "see" lines connecting each of the category pairs in two maps, filter the output using awk and then into *d.graph*:

<div class="code">

    r.distance map=map1,map2 | \
      awk -F: '{print "move",$4,$5,"\ndraw",$6,$7}' | d.graph -m

</div>

To create a vector map of all the "map1" coordinates, filter the output into awk and then into *v.in.ascii*:

<div class="code">

    r.distance map=map1,map2 | \
      awk -F: '{print $4,$5}' | v.in.ascii format=point output=name separator=space

</div>

## <span id="see-also">SEE ALSO</span>

*[r.buffer](r.buffer.html), [r.cost](r.cost.html), [r.drain](r.drain.html), [r.grow](r.grow.html), [r.grow.distance](r.grow.distance.html), [v.distance](v.distance.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.distance source code](https://github.com/OSGeo/grass/tree/main/raster/r.distance) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.distance))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
