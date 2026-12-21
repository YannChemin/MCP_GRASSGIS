<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.delaunay3d*** - Creates a 3D triangulation from an input vector map containing points or centroids.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [3D triangulation](keywords.html#3D%20triangulation)

## SYNOPSIS

<div id="name">

**v.delaunay3d**  

</div>

**v.delaunay3d --help**  

<div id="synopsis">

**v.delaunay3d** \[-**pl**\] **input**=*name* \[**layer**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Perform plain triangulation

**-l**  
Output triangulation as a graph (lines), not faces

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
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.delaunay3d* performs 3D Delaunay triangulation on input 3D vector point map. Resultant facets (ie. triangles) of tetrahedral network (TEN) are written as faces to the output vector map. If **-l** flag is given, the module writes edges of the network as lines instead of faces. By **-p** flag the user can perform plain 3D triangulation instead of Delaunay triangulation. In the plain triangulation the facets depends on the insertion order of the vertices.

## <span id="notes">NOTES</span>

3D triangulation is performed by the [CGAL](https://www.cgal.org) library.

Centroids are treated as points when reading data from the input vector map. Note that input vector map must be 3D, the output is always 3D.

## <span id="example">EXAMPLE</span>

<div class="code">

    # generate random 3D points
    v.random out=rp n=100 zmax=100 -z
    # perform 3D triangulation
    v.delaunay3d input=rp output=rp_ten
    ...
    Number of vertices: 100
    Number of edges: 626
    Number of triangles: 1019
    Number of tetrahedrons: 492

</div>

## <span id="references">REFERENCES</span>

- [CGAL 4.2 - 3D Triangulations](https://doc.cgal.org/4.2/CGAL.CGAL.3D-Triangulations/html/index.html)

## <span id="see-also">SEE ALSO</span>

*[v.delaunay](https://grass.osgeo.org/grass-stable/manuals/v.delaunay.html)*

## <span id="author">AUTHOR</span>

Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.delaunay3d source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.delaunay3d) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.delaunay3d))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
