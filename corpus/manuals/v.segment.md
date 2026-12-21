<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.segment*** - Creates points/segments from input vector lines and positions.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [node](keywords.html#node), [point](keywords.html#point), [segment](keywords.html#segment), [vertex](keywords.html#vertex)

## SYNOPSIS

<div id="name">

**v.segment**  

</div>

**v.segment --help**  

<div id="synopsis">

**v.segment** **input**=*name* \[**layer**=*string*\] **output**=*name* \[**rules**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input vector lines map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**output**=*name* **\[required\]**  
Name for output vector map

**rules**=*name*  
Name of file containing segment rules

'-' for standard input

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#extraction-of-a-line-segment" class="toc">Extraction of a line segment</a>
  - <a href="#parallel-line-segments" class="toc">Parallel line segments</a>
  - <a href="#points-equidistant-along-the-tracks" class="toc">Points equidistant along the tracks</a>
  - <a href="#points-equidistant-along-and-offset-the-tracks" class="toc">Points equidistant along and offset the tracks</a>
  - <a href="#points-equidistant-in-percent-along-and-offset-the-tracks" class="toc">Points equidistant in percent along and offset the tracks</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.segment* generates segments or points from input lines and from positions read from a text file or '`stdin`'. It includes the creation of parallel lines or points in given destination from the line.

The format is:

<div class="code">

    P <point id>   <line cat> <offset> [<side offset>]
    L <segment id> <line cat> <start offset> <end offset> [<side offset>]

</div>

The offsets can be percent values of the line length. If the offsets are negative, they start from the end node of the line. -0 means the end of the line.

The user could send to `stdin` something like:

<div class="code">

    P 1 356 24.56
    P 2 495 12.31
    P 3 500 -12.31
    P 4 510 -20%
    ...

</div>

(pipe or redirect from file into the command).  

## <span id="notes">NOTES</span>

A segment is only created for the first line found of the specified category.

Points are generated along the lines at the given distance(s) or percent(s) of the line length from the beginning or end, if offsets are negative, of the vector line.

The side offset is the orthogonal distance from the line. Positive side offsets are to the right side of the line going forward, negative offsets are to the left (*d.vect* with *display=shape,dir* shows the direction of vector lines). As the segment distance is measured along the original line, side-offset lines will be longer than the start-end segment distance for outside corners of curving lines, and shorter for inside corners.

All offsets are measured in map units (see "*g.proj -p*") or percents of the line length, if followed by a % character.

To place a point in the middle of a line, 50% offset can be used or the *v.to.db* module may be used to find the line's length. Then half of that distance can be used as the along-line offset.

## <span id="examples">EXAMPLES</span>

The examples are based on the North Carolina sample dataset.

### <span id="extraction-of-a-line-segment">Extraction of a line segment</span>

Extract line segment from 400m to 5000m from beginning of line 1:

<div class="code">

    # extract lines from railroad map:
    v.extract input=railroads output=myrr cats=1

    # join segments into polyline and reassign category numbers
    v.build.polylines myrr out=myrr_pol
    v.category input=myrr_pol output=myrailroads option=add

    # zoom to an area of interest
    g.region vector=myrailroads -p

    # show line, category, direction (to find the beginning)
    d.mon wx0
    d.vect map=myrailroads display=shape,cat,dir lsize=12

    # extract line segment from 400m to 5000m from beginning of line 1
    echo "L 1 1 400 5000" | v.segment input=myrailroads output=myrailroads_segl
    d.erase
    d.vect map=myrailroads
    d.vect map=myrailroads_segl col=green width=2

    # set node at 5000m from beginning of line 1
    echo "P 1 1 5000" | v.segment input=myrailroads output=myrailroads_segp
    d.vect map=myrailroads_segp icon=basic/circle color=red fcolor=red size=5

</div>

![](v_segment_subline.jpg)  
Extract line segment from 400m to 5000m from beginning of line 1

### <span id="parallel-line-segments">Parallel line segments</span>

Creation of parallel, 1km long line segments along the first 8km of track, offset 500m to the left of the tracks:

<div class="code">

    v.segment input=myrailroads output=myrailroads_segl_side << EOF
    L 1 1 1000 2000 -500
    L 2 1 3000 4000 -500
    L 3 1 5000 6000 -500
    L 4 1 7000 8000 -500
    EOF
    d.erase
    d.vect map=myrailroads display=shape,dir
    d.vect -c map=myrailroads_segl_side width=2

</div>

### <span id="points-equidistant-along-the-tracks">Points equidistant along the tracks</span>

Creation of a series of points, spaced every 2km along the tracks:

<div class="code">

    v.segment input=myrailroads output=myrailroads_pt2km << EOF
    P 1 1 1000
    P 2 1 3000
    P 3 1 5000
    P 4 1 7000
    EOF
    d.erase
    d.vect map=myrailroads display=shape,dir
    d.vect map=myrailroads_pt2km icon=basic/circle color=blue fcolor=blue size=5

</div>

![](v_segment_spaced_points.jpg)  
A series of points, spaced every 2km along the tracks

### <span id="points-equidistant-along-and-offset-the-tracks">Points equidistant along and offset the tracks</span>

Creation of a series of points, spaced every 2km along the tracks, offset 500m to the right:

<div class="code">

    v.segment input=myrailroads output=myrailroads_pt2kmO500m << EOF
    P 1 1 1000 500
    P 2 1 3000 500
    P 3 1 5000 500
    P 4 1 7000 500
    EOF
    d.erase
    d.vect map=myrailroads display=shape,dir
    d.vect map=myrailroads_pt2kmO500m icon=basic/circle color=aqua fcolor=aqua size=5

</div>

![](v_segment_spaced_right_points.jpg)  
A series of points, spaced every 2km along the tracks, offset 500m to the right

### <span id="points-equidistant-in-percent-along-and-offset-the-tracks">Points equidistant in percent along and offset the tracks</span>

Creation of a series of points, spaced every 10% of the line's length along the tracks from the end of the line up to the middle point, offset 500m to the right:

<div class="code">

    v.segment input=myrailroads output=myrailroads_pt10pctO500m << EOF
    P 1 1  -0% 500
    P 2 1 -10% 500
    P 3 1 -20% 500
    P 4 1 -30% 500
    P 5 1 -40% 500
    P 6 1 -50% 500
    EOF
    d.erase
    d.vect map=myrailroads display=shape,dir
    d.vect map=myrailroads_pt10pctO500m icon=basic/circle color=red fcolor=black size=5

</div>

![](v_segment_spaced_percent_points.jpg)  
A series of points, spaced every 10% of the line's length along the tracks from the end of the line up to the middle point, offset 500m to the right

## <span id="known-issues">KNOWN ISSUES</span>

There is a problem with side-offset parallel line generation for inside corners.

## <span id="see-also">SEE ALSO</span>

*[LRS tutorial](lrs.html) (Linear Referencing System),  
[d.vect](d.vect.html), [v.build.polylines](v.build.polylines.html), [v.lrs.segment](v.lrs.segment.html), [v.parallel](v.parallel.html), [v.split](v.split.html), [v.to.db](v.to.db.html), [v.to.points](v.to.points.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.segment source code](https://github.com/OSGeo/grass/tree/main/vector/v.segment) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.segment))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
