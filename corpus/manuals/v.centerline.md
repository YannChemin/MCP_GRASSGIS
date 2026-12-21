<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.centerline*** - Creates a central line of a map of lines

## KEYWORDS

[vector](vector.html), [lines central](topic_lines_central.html)

## SYNOPSIS

<div id="name">

**v.centerline**  

</div>

**v.centerline --help**  

<div id="synopsis">

**v.centerline** \[-**tm**\] **input**=*name* **output**=*name* \[**range**=*float*\] \[**refline**=*integer*\] \[**vertices**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Use transversal line algorithm

**-m**  
Use approximate median instead of mean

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

**range**=*float*  
Distance (in map units) of search radius

**refline**=*integer*  
Category of the line to use as initial reference

**vertices**=*integer*  
Number of vertices for center line

Default: *20*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.centerline* creates a new map with a line representing an approximation of the central tendency of a series of input lines that all have similar trajectories. This can for example, be the central line of a river represented by its two sides, or a line representing the general direction of a series of flight paths, etc.

Two algorithms are proposed in the module, both based on the idea of using a reference line, creating a series of reference points along this line and then finding the coordinates of corresponding points on all the input lines. The default algorithm uses closest distance to identify corresponding points, while the second algorithm (**t** flag) draws perpendicular transversals at the reference points and uses the intersections of these transversals with the other lines as corresponding points.

In detail, the default algorithm goes as follows:

- choose one of the input lines as reference line
- create a series of points at regular intervals on this line
- for each of these points:
  - find the closest point on each of the input lines
  - get the coordinates of those points
  - calculate the mean or (mathematical) median of these coordinates
- use the calculated means (or medians) as vertices of the new line

The transversals algorithm goes as follows:

- choose one of the input lines as reference line
- create a series of perpendicular (transversal) lines at regular intervals on this line
- for each of these transversals:
  - find the intersection points of the transversal with all input lines
  - get the coordinates of those points
  - calculate the mean or (mathematical) median of these coordinates
- use the calculated means (or medians) as vertices of the new line

The user can change three parameters in the algorithms: the choice of the reference line (**refline**), the number of vertices to calculate (**vertices**) and the search range (**range**), i.e. for the default algorithm the maximum distance of corresponding points from the reference line and for the second algorithm the length of the transversals on each side of the reference line.

If no reference line is given the module choses the reference line by determining the mean distance of the midpoint of each line to the midpoints of all other lines. The line with the lowest mean distance is then chosen as the reference line. If no range is given, the module uses the mean of the above mean distances as the range for the transversals algorithm, and an unlimited search range for the default algorithm.

If the **m** flag is set and there are more than 2 lines in the input file, the module calculates the mathematical median of the x and of the y coordinates.

## <span id="notes">NOTES</span>

This module is more of a proof of concept showing that an approximate solution to the problem is possible with existing GRASS modules. A C-based solution would probably be much more efficient.

The median in this module is **not** the geometric median, but the simple mathematical median respectively of the x and the y coordinates.

The transversals algorithm is very sensitive to the range parameter. The user might want to play around with this parameter to find the best value.

Increasing the number of vertices should have a smoothing effect on the resulting line, but in the case of the transversals algorithm it can possibly lead to more instability.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.centerline input=flightpaths output=center_line_mean
    v.centerline -m input=flightpaths output=center_line_median
    v.centerline input=flightpaths output=center_line_mean_5000 range=5000
    v.centerline -t input=flightpaths output=center_line_mean_t
    v.centerline -t input=flightpaths output=center_line_mean_t_8000 range=8000

</div>

<img src="v_centerline_flightpaths.png" data-border="1" />  
Different centerlines resulting from variations in the parameters and flags

<div class="code">

    v.centerline input=river output=center_line
    v.centerline -t input=river output=river_center_t

</div>

<img src="v_centerline_river.png" data-border="1" />  
Mean central line (median only makes sense if number of lines \> 2) for distance (red) and transversals (blue) algorithms, the latter with automatically determined range

## <span id="see-also">SEE ALSO</span>

*[v.segment](https://grass.osgeo.org/grass-stable/manuals/v.segment.html), [v.distance](https://grass.osgeo.org/grass-stable/manuals/v.distance.html)*  
Similar addons: *[v.centerpoint](v.centerpoint.html)*

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [v.centerline source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.centerline) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.centerline))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
