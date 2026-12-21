<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.delaunay*** - Creates a Delaunay triangulation from an input vector map containing points or centroids.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [triangulation](keywords.html#triangulation)

## SYNOPSIS

<div id="name">

**v.delaunay**  

</div>

**v.delaunay --help**  

<div id="synopsis">

**v.delaunay** \[-**rl**\] **input**=*name* \[**layer**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use only points in current region

**-l**  
Output triangulation as a graph (lines), not areas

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

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.delaunay* uses an existing vector points map (**input**) to create a Delaunay triangulation vector map (**output**).

Delaunay triangulation example (red-yellow points are the data points from which the triangulation was generated):

<img src="v_delaunay.png" data-border="1" />

## <span id="example">EXAMPLE</span>

Commands used with the North Carolina dataset to create the above figure (subset shown in figure).

<div class="code">

    g.region n=220750 s=219950 w=638300 e=639000 -p
    v.delaunay input=elev_lid792_randpts output=elev_lid792_randpts_delaunay

</div>

## <span id="references">REFERENCES</span>

*Leonid Guibas and Jorge Stolfi, (1985). Primitives for the Manipulation of General Subdivisions and the Computation of Voronoi Diagrams, ACM Transactions on Graphics, Vol 4, No. 2, April 1985, Pages 74-123*

## <span id="see-also">SEE ALSO</span>

*[v.voronoi](v.voronoi.html), [v.hull](v.hull.html)*

[Delaunay triangulation (Wikipedia)](https://en.wikipedia.org/wiki/Delaunay_triangulation)

## <span id="authors">AUTHORS</span>

Martin Pavlovsky, Google Summer of Code 2008, Student  
Paul Kelly, Mentor  
Based on "dct" by Geoff Leach, Department of Computer Science, RMIT.  

## SOURCE CODE

Available at: [v.delaunay source code](https://github.com/OSGeo/grass/tree/main/vector/v.delaunay) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.delaunay))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
