<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.clean*** - Toolset for cleaning topology of vector map.

## KEYWORDS

[vector](vector.html), [topology](topic_topology.html), [geometry](keywords.html#geometry), [snapping](keywords.html#snapping)

## SYNOPSIS

<div id="name">

**v.clean**  

</div>

**v.clean --help**  

<div id="synopsis">

**v.clean** \[-**bc**\] **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**error**=*name*\] **tool**=*string*\[,*string*,...\] \[**threshold**=*float*\[,*float*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Do not build topology for the output vector

**-c**  
Combine tools with recommended follow-up tools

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
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area, face, kernel*

Default: *point,line,boundary,centroid,area,face,kernel*

**output**=*name* **\[required\]**  
Name for output vector map

**error**=*name*  
Name of output map where errors are written

**tool**=*string\[,*string*,...\]* **\[required\]**  
Cleaning tool

Options: *break, snap, rmdangle, chdangle, rmbridge, chbridge, rmdupl, rmdac, bpol, prune, rmarea, rmline, rmsa*

**break**: break lines at each intersection

**snap**: snap lines to vertex in threshold

**rmdangle**: remove dangles, threshold ignored if \< 0

**chdangle**: change the type of boundary dangle to line, threshold ignored if \< 0, input line type is ignored

**rmbridge**: remove bridges connecting area and island or 2 islands

**chbridge**: change the type of bridges connecting area and island or 2 islands from boundary to line

**rmdupl**: remove duplicate geometry features (pay attention to categories!)

**rmdac**: remove duplicate area centroids ('type' option ignored)

**bpol**: break (topologically clean) polygons (imported from non topological format, like ShapeFile). Boundaries are broken on each point shared between 2 and more polygons where angles of segments are different

**prune**: remove vertices in threshold from lines and boundaries, boundary is pruned only if topology is not damaged (new intersection, changed attachment of centroid), first and last segment of the boundary is never changed

**rmarea**: remove small areas, the longest boundary with adjacent area is removed

**rmline**: remove all lines or boundaries of zero length, threshold is ignored

**rmsa**: remove small angles between lines at nodes

**threshold**=*float\[,*float*,...\]*  
One value for each tool; for threshold units, see each tool

Default: 0.0\[,0.0,...\])

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#break-lines/boundaries" class="toc">Break lines/boundaries</a>
  - <a href="#remove-duplicate-geometry-features" class="toc">Remove duplicate geometry features</a>
  - <a href="#remove-dangles-or-change-boundary-dangles-to-type-line" class="toc">Remove dangles or change boundary dangles to type line</a>
  - <a href="#remove-or-change-bridges-connecting-an-area-and-an-island-or-two-islands" class="toc">Remove or change bridges connecting an area and an island or two islands</a>
  - <a href="#snap-lines-to-vertex-in-threshold" class="toc">Snap lines to vertex in threshold</a>
  - <a href="#remove-duplicate-area-centroids" class="toc">Remove duplicate area centroids</a>
  - <a href="#break-(topologically-clean)-areas-(imported-from-a-non-topological%0Aformat-like-shapefile)" class="toc">Break (topologically clean) areas (imported from a non topological format like ShapeFile)</a>
  - <a href="#remove-vertices-in-threshold-from-lines-and-boundaries" class="toc">Remove vertices in threshold from lines and boundaries</a>
  - <a href="#remove-small-areas" class="toc">Remove small areas</a>
  - <a href="#remove-all-lines-or-boundaries-of-zero-length" class="toc">Remove all lines or boundaries of zero length</a>
  - <a href="#remove-small-angles-between-lines-at-nodes" class="toc">Remove small angles between lines at nodes</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#snap-lines-to-vertex-in-threshold" class="toc">Snap lines to vertex in threshold</a>
  - <a href="#inspecting-the-topological-errors-visually" class="toc">Inspecting the topological errors visually</a>
  - <a href="#cleaning-ogr-imported-data-(simple-feature-data)-such-as-shape-file" class="toc">Cleaning OGR imported data (Simple Feature data) such as SHAPE file</a>
  - <a href="#extracting-intersection-points-of-vector-lines" class="toc">Extracting intersection points of vector lines</a>
  - <a href="#break-lines" class="toc">Break lines</a>
  - <a href="#remove-all-lines-of-zero-length" class="toc">Remove all lines of zero length</a>
  - <a href="#repeatedly-remove-dangling-lines-up-to-50m-length" class="toc">Repeatedly remove dangling lines up to 50m length</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.clean* allows the user to automatically fix topology of vector maps. Several tools may be listed to be executed sequentially. In this case, also the threshold parameter requires several values to be listed accordingly. An error map is optionally written which stores the erroneous geometries.

### <span id="break-lines/boundaries">Break lines/boundaries</span>

*tool=break*

The *break* tool breaks lines/boundaries at intersections and it also breaks lines/boundaries forming a collapsed loop. For example, 0.0;1.0;0.0 is broken at 1.0.

Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if *v.clean* is run with several tools.

Hint: Breaking lines should be followed by removing duplicates, e.g. *v.clean ... tool=break,rmdupl*. If the *-c* flag is used with *v.clean ... tool=break*, duplicates are automatically removed.

### <span id="remove-duplicate-geometry-features">Remove duplicate geometry features</span>

*tool=rmdupl*

The *rmdupl* tool removes geometry features with identical coordinates. Categories are merged. If a point and a centroid have identical coordinates, one of them will be removed if both points and centroids are selected with *v.clean ... type=point,centroid*. The same applies for lines and boundaries.

Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if *v.clean* is run with several tools.

The *rmdupl* tool should be used after breaking lines and breaking polygons.

### <span id="remove-dangles-or-change-boundary-dangles-to-type-line">Remove dangles or change boundary dangles to type line</span>

*tool=rmdangle* and *tool=chdangle*

A line/boundary is considered to be a dangle if no other line of given *type* is on at least one end node. If a dangle is formed by several lines, such a string of lines is taken as one dangle and line lengths are summarized. The *rmdangle* tool deletes a dangle if the (combined) length is shorter than *thresh* or *thresh* \< 0. If the combined length is larger than *thresh*, nothing is deleted.

Threshold has to be given as maximum line/boundary length in map units; for latitude-longitude projects in degrees. Dangles shorter than *thresh* are removed sequentially. All dangles will be removed if *thresh* \< 0.

With *thresh* \< 0, only closed loops and lines connecting loops will remain. This is useful to remove all incorrect boundaries after other cleaning operations with *thres* is \< 0. Areas can then be successfully built.

To preferentially remove shortest dangles first, a first pass with a small *thresh* value can be followed by subsequent passes with higher *thresh* values. This can be done as one *v.clean* job by listing the tool several times and by defining a list of increasing *thresh* values.

The *chdangle* tool is similar to the *rmdangle* tool, but works only on boundaries and changes dangling boundaries to lines instead of removing them.

### <span id="remove-or-change-bridges-connecting-an-area-and-an-island-or-two-islands">Remove or change bridges connecting an area and an island or two islands</span>

*tool=rmbridge* and *tool=chbridge*

A bridge is an area type connection of an island (polygon in a polygon) to the outer polygon. This is topologically incorrect (but OGC Simple Features allow it). The *rmbridge* tool removes bridges and the *chbridge* tool changes bridges to type line:

<div class="code">

        +-------------+             +-------------+   +-------------+
        |            P|  P: polygon |            P|   |            P|
        |    +---+    |  I: island  |    +---+    |   |    +---+    |
        |    | I |    |  B: bridge  |    | I |    |   |    | I |    |
        |    |   |    |  L: line    |    |   |    |   |    |   |    |
        |    +-+-+    |             |    +---+    |   |    +-.-+    |
        |      |      |             |             |   |      .      |
        |      | B    |             |             |   |      . L    |
        |      |      |             |             |   |      .      |
        +------+------+             +-------------+   +-------------+

</div>

Islands and areas must be already clean, i.e. without dangles or small angles, e.g. *v.clean ... type=boundary tool=rmdangle,rmsa,break,rmdupl,rmbridge thresh=-1,0,0,0,0*.

Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if *v.clean* is run with several tools.

### <span id="snap-lines-to-vertex-in-threshold">Snap lines to vertex in threshold</span>

*tool=snap*

The *snap* tool snaps vertices to another vertex not farther away than *thresh*. If there is no other vertex within *thresh*, no snapping will be done. The *type* option can have a strong influence on the result. A too large threshold and *type=boundary* can severely damage area topology, beyond repair.

Threshold gives maximum distance to another vertex in map units, for latitude-longitude projects in degrees.

Snapped boundaries may need to be cleaned with *break,rmdupl,rmsa*. If the *-c* flag is used with *v.clean tool=snap*, the sequence of *break,rmdupl,rmsa* is automatically repeated after snapping until no more small angles a left. Additional cleaning with e.g. *tool=rmdangle*may be necessary.

### <span id="remove-duplicate-area-centroids">Remove duplicate area centroids</span>

*tool=rmdac*

The *rmdac* tool removes duplicate area centroids that can result from deleting boundaries.

Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if *v.clean* is run with several tools.

### Break (topologically clean) areas (imported from a non topological format like ShapeFile)

*tool=bpol*

The *bpol* tool breaks boundaries on each point shared between 2 and more areas where angles of boundary segments are different and on all boundary nodes (start and end points of each boundary). The *bpol* tool behaves similar to *break* for boundaries, but does not break collapsed loops. The *bpol* tool is faster than the *break* tool but needs more memory.

Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if *v.clean* is run with several tools.

The *bpol* tool should be followed by *rmdupl*. If the *-c* flag is used with *v.clean ... tool=bpol*, duplicates are automatically removed.

### <span id="remove-vertices-in-threshold-from-lines-and-boundaries">Remove vertices in threshold from lines and boundaries</span>

*tool=prune*

The *prune* tool simplifies lines and boundaries by removing vertices according to threshold. This tool preserves area topology, areas are never deleted and centroid attachment is never changed. *[v.generalize](v.generalize.html)* offers much more functionality for line simplification but does not preserve area topology.

### <span id="remove-small-areas">Remove small areas</span>

*tool=rmarea*

The *rmarea* tool removes all areas \<= *thresh*. The longest boundary with an adjacent area is removed or all boundaries if there is no adjacent area. Area categories are not combined when a small area is merged with a larger area.

Threshold must always be in square meters, also for latitude-longitude projects or projects with units other than meters.

### <span id="remove-all-lines-or-boundaries-of-zero-length">Remove all lines or boundaries of zero length</span>

*tool=rmline*

The *rmline* tool removes all lines or boundaries of zero length that may have resulted from other cleaning operations. Zero length boundaries are redundant and do not influence area topology.

Threshold does not apply (it is ignored), use an arbitrary value (e.g., 0) if *v.clean* is run with several tools.

### <span id="remove-small-angles-between-lines-at-nodes">Remove small angles between lines at nodes</span>

*tool=rmsa*

The *rmsa* tool only concerns angles which are so small that the calculated angle is 0. The following figure should help demonstrate what the tool does.

Threshold does not apply, use dummy value if *v.clean* is run with several tools.

|                                                |
|------------------------------------------------|
| <img src="v_clean_rmsa.png" data-border="1" /> |
| *tool=rmsa*                                    |

The *rmsa* tool should be followed by *break,rmdupl*. The *rmsa* tool followed by *break,rmdupl* may need to be run more than once to remove all small angles. If the *-c* flag is used with *v.clean ... tool=rmsa*, the sequence of *rmsa,break,rmdupl* is automatically repeated until no more small angles a left.

## <span id="notes">NOTES</span>

The user does **not** have to run *[v.build](v.build.html)* on the *output* vector, unless the *-b* flag was used. The *-b* flag affects **only** the *output* vector - topology is always built for *error* vector.

## <span id="examples">EXAMPLES</span>

### <span id="snap-lines-to-vertex-in-threshold">Snap lines to vertex in threshold</span>

<div class="code">

    v.clean input=testmap output=cleanmap tool=snap threshold=1

</div>

### <span id="inspecting-the-topological-errors-visually">Inspecting the topological errors visually</span>

Both *[v.build](v.build.html)* and *v.clean* can collect the topological errors into a vector map:

<div class="code">

    v.build -e map=imported error=build_errors
    v.clean -c input=imported output=clean error=cleaning_errors tool=snap,rmdangle,rmbridge,chbridge,bpol,prune threshold=5

</div>

The vector maps can be visualized together with the original data by the following set of display commands:

<div class="code">

    d.vect map=imported color=26:26:26 fill_color=77:77:77 width=5
    d.vect map=build_errors color=255:33:36 fill_color=none width=5 icon=basic/point size=30
    d.vect map=cleaning_errors color=255:33:36 fill_color=none width=5 icon=basic/point size=30

</div>

<div align="center">

![topological errors](v_clean.png)  
*Figure: Topological errors detected in the original data (left) and cleaned data (right)*

</div>

### <span id="cleaning-ogr-imported-data-(simple-feature-data)-such-as-shape-file">Cleaning OGR imported data (Simple Feature data) such as SHAPE file</span>

The import of areas with *[v.in.ogr](v.in.ogr.html) -c* (no cleaning) requires a subsequent run of *v.clean* to update the map to a topologically valid structure (removal of duplicate collinear lines etc). The tools used for that are *bpol* and *rmdupl*:

<div class="code">

    v.clean input=areamap output=areamap_clean tool=bpol,rmdupl type=boundary

</div>

### <span id="extracting-intersection-points-of-vector-lines">Extracting intersection points of vector lines</span>

<div class="code">

    v.clean input=lines1 output=lines2 err=points tool=break type=line

</div>

Intersection points are written to 'points' map.

### <span id="break-lines">Break lines</span>

*v.clean* will break the lines where they cross, creating new node if needed. Example:

<div class="code">

    v.in.ascii -n out=crossed_lines format=standard << EOF
    L 2
     0 5
     10 5
    L 2
     5 0
     5 10
    EOF

    v.clean in=crossed_lines out=crossed_lines_brk \
            error=intersection tool=break type=line

</div>

### <span id="remove-all-lines-of-zero-length">Remove all lines of zero length</span>

<div class="code">

    v.out.ascii zero format=standard
    L  2 1
     -819832.09065589 -987825.2187231
     -806227.28362601 -971104.80702988
     1     1
    L  2 1
     -799165.24638913 -972974.16982788
     -799165.24638913 -972974.16982788
     1     2

    v.clean input=zero output=zero_clean tool=rmline type=line

    v.out.ascii zero_clean format=standard
    L  2 1
     -819832.09065589 -987825.2187231
     -806227.28362601 -971104.80702988
     1     1

</div>

v.clean type=boundary would remove nothing.

### <span id="repeatedly-remove-dangling-lines-up-to-50m-length">Repeatedly remove dangling lines up to 50m length</span>

<div class="code">

    v.clean input=testmap output=cleanmap type=line \
            tool=rmdangle,rmdangle,rmdangle,rmdangle threshold=5,10,20,50

</div>

## <span id="see-also">SEE ALSO</span>

*[v.info](v.info.html), [v.build](v.build.html), [g.gui.vdigit](g.gui.vdigit.html), [v.edit](v.edit.html), [v.fill.holes](v.fill.holes.html), [v.generalize](v.generalize.html)*

## <span id="authors">AUTHORS</span>

David Gerdes, U.S. Army Construction Engineering Research Laboratory  
Radim Blazek, ITC-irst, Trento, Italy  
Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy

## SOURCE CODE

Available at: [v.clean source code](https://github.com/OSGeo/grass/tree/main/vector/v.clean) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.clean))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
