<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.to.vect*** - Converts a raster map into a vector map.

## KEYWORDS

[raster](raster.html), [conversion](topic_conversion.html), [geometry](keywords.html#geometry), [vectorization](keywords.html#vectorization)

## SYNOPSIS

<div id="name">

**r.to.vect**  

</div>

**r.to.vect --help**  

<div id="synopsis">

**r.to.vect** \[-**svzbct**\] **input**=*name* **output**=*name* **type**=*string* \[**column**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Smooth corners of area features

**-v**  
Use raster values as categories instead of unique sequence (CELL only)

**-z**  
Write raster values as z coordinate

Table is not created. Currently supported only for points.

**-b**  
Do not build vector topology

Recommended for massive point conversion

**-c**  
Move centroids to more central locations within areas

Default: centroids are located anywhere in areas, often close to boundaries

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output vector map

**type**=*string* **\[required\]**  
Output feature type

Options: *point, line, area*

**column**=*name*  
Name of attribute column to store value

Name must be SQL compliant

Default: *value*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#point-conversion" class="toc">Point conversion</a>
  - <a href="#line-conversion" class="toc">Line conversion</a>
  - <a href="#area-conversion" class="toc">Area conversion</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.to.vect* scans the named **input** raster map layer, extracts points, lines or area edge features from it, converts data to GRASS vector format.

### <span id="point-conversion">Point conversion</span>

The *r.to.vect* program extracts data from a GRASS raster map layer and stores output in a new GRASS *vector* file.

### <span id="line-conversion">Line conversion</span>

*r.to.vect* assumes that the *input* map has been thinned using *[r.thin](r.thin.html)*.

*r.to.vect* extracts vectors (aka, "arcs") from a raster map. These arcs may represent linear features (like roads or streams), or may represent area edge features (like political boundaries, or soil mapping units).

*[r.thin](r.thin.html)* and *r.to.vect* may create excessive nodes at every junction, and may create small spurs or "dangling lines" during the thinning and vectorization process. These excessive nodes and spurs may be removed using *[v.clean](v.clean.html)*.

### <span id="area-conversion">Area conversion</span>

*r.to.vect* first traces the perimeter of each unique area in the raster map layer and creates vector data to represent it. The cell category values for the raster map layer will be used to create attribute information for the resultant vector area edge data.

A true vector tracing of the area edges might appear blocky, since the vectors outline the edges of raster data that are stored in rectangular cells. To produce a better-looking vector map, *r.to.vect* smoothes the corners of the vector data as they are being extracted. At each change in direction (i.e., each corner), the two midpoints of the corner cell (half the cell's height and width) are taken, and the line segment connecting them is used to outline this corner in the resultant vector map. (The cell's cornermost node is ignored.) Because vectors are smoothed by this program, the resulting vector map will not be "true" to the raster map from which it was created. The user should check the resolution of the geographic region (and the original data) to estimate the possible error introduced by smoothing.

*r.to.vect* extracts only area edges from the named raster input file. If the raster map contains other data (i.e., line edges, or point data) the output may be wrong.

By default, area centroids are often located close to boundaries and not in the middle of an area. Centroids can be more centrally located with the *-c* flag.

## <span id="examples">EXAMPLES</span>

The examples are based on the North Carolina sample dataset:

**Conversion of raster points to vector points:**

Random sampling of points:

<div class="code">

    g.region raster=elevation -p
    # random sampling of points (note that r.random also writes vector points)
    r.random elevation raster_output=elevrand1000 n=1000
    r.to.vect input=elevrand1000 output=elevrand1000 type=point
    # univariate statistics of sample points
    v.univar elevrand1000 column=value type=point
    # compare to univariate statistics on original full raster map
    r.univar elevation

</div>

**Conversion of raster lines to vector lines:**

Vectorization of streams in watershed basins map:

<div class="code">

    g.region raster=elevation -p
    r.watershed elev=elevation stream=elev.streams thresh=50000
    r.to.vect -s input=elev.streams output=elev_streams type=line
    # drop "label" column which is superfluous in this example
    v.db.dropcolumn map=elev_streams column=label
    v.db.renamecolumn map=elev_streams column=value,basin_id
    # report length per basin ID
    v.report map=elev_streams option=length units=meters sort=asc

</div>

**Conversion of raster polygons to vector polygons:**

Vectorization of simplified landuse class map:

<div class="code">

    g.region raster=landclass96 -p
    # we smooth corners of area features
    r.to.vect -s input=landclass96 output=my_landclass96 type=area
    v.colors my_landclass96 color=random

</div>

## <span id="known-issues">KNOWN ISSUES</span>

For type=line the input raster map MUST be thinned by *[r.thin](r.thin.html)*; if not, *r.to.vect* may crash.

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.thin](r.thin.html), [v.clean](v.clean.html)*

## <span id="authors">AUTHORS</span>

**Point support**  
Bill Brown  
  
**Line support**  
Mike Baba  
DBA Systems, Inc.  
10560 Arrowhead Drive  
Fairfax, Virginia 22030  
  
**Area support**  
*Original* version of *r.poly*:  
Jean Ezell and Andrew Heekin,  
U.S. Army Construction Engineering Research Laboratory

*Modified* program for smoothed lines:  
David Satnik, Central Washington University  
Updated 2001 by Andrea Aime, Modena, Italy  
  
**Update**  
Original r.to.sites, r.line and r.poly merged and updated to 5.7 by Radim Blazek

## SOURCE CODE

Available at: [r.to.vect source code](https://github.com/OSGeo/grass/tree/main/raster/r.to.vect) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.to.vect))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
