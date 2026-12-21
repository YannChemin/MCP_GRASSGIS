<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what.spoly*** - Queries vector map with overlapping "spaghetti" polygons (e.g. Landsat footprints) at given location. Polygons must have not intersected boundaries.

## KEYWORDS

[vector](vector.html), [topology](topic_topology.html)

## SYNOPSIS

<div id="name">

**v.what.spoly**  

</div>

**v.what.spoly --help**  

<div id="synopsis">

**v.what.spoly** \[-**p**\] **input**=*name* \[**output**=*name*\] **coor**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Only print selected polygons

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
Name of input polygon vector map

**output**=*name*  
Name of output vector map

**coor**=*name* **\[required\]**  
Coordinates to query

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.what.spoly* queries vector map with overlaping "spaghetti" polygons (e.g. Landsat footprints) at given location. Polygons must have not intersected boundaries (not cleaned).

## <span id="notes">NOTES</span>

Module only runs in locations with Cartesian coordinates. Module needs GDAL utilities and GDAL-Python to be installed.

## <span id="examples">EXAMPLES</span>

<div class="code">

        v.what.spoly.py input=poly out=poly_select coor=465113.204082,5436513.2449

</div>

## <span id="see-also">SEE ALSO</span>

*[v.what](https://grass.osgeo.org/grass-stable/manuals/v.what.html)*

## <span id="author">AUTHOR</span>

Alexander Muriy (IEG RAS, Moscow)

## SOURCE CODE

Available at: [v.what.spoly source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.what.spoly) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.what.spoly))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
