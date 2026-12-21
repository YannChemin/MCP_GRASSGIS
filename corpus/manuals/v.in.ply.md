<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.ply*** - Creates a vector map from a PLY file.

## KEYWORDS

[vector](vector.html), [import](topic_import.html)

## SYNOPSIS

<div id="name">

**v.in.ply**  

</div>

**v.in.ply --help**  

<div id="synopsis">

**v.in.ply** \[-**tbp**\] **input**=*name* **output**=*name* \[**x**=*integer*\] \[**y**=*integer*\] \[**z**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Do not create attribute table

**-b**  
Do not build topology

**-p**  
Only print PLY element types and their properties.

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
Name of input file to be imported

'-' for standard input

**output**=*name* **\[required\]**  
Name for output vector map

**x**=*integer*  
Number of vertex property used as x coordinate

First vertex property is 1

Default: *1*

**y**=*integer*  
Number of vertex property used as y coordinate

First vertex property is 1

Default: *2*

**z**=*integer*  
Number of vertex property used as z coordinate

First vertex property is 1. If 0, z coordinate is not used

Default: *3*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.ply* imports a vector map in PLY vector format. A PLY file always holds a number of vertices which are imported as points. PLY vertices can have a number of properties in addition to their coordinates. These properties are stored in an attribute table. For larger PLY files with many vertices (\> 1000) it is highly recommended to not use DBF as database driver, but SQLite (default in GRASS GIS 7), PostgreSQL or MySQL, because the DBF driver is rather slow and can consume a lot of memory. The database driver can be set with *db.connect*.

## <span id="notes">NOTES</span>

*v.in.ply* is designed for large point clouds with the possibility to have only coordinates, and no attribute table (for speed reasons).

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.in.ply input=myfile.ply output=myfile

</div>

## <span id="references">REFERENCES</span>

<https://paulbourke.net/dataformats/ply>  
<https://sites.cc.gatech.edu/projects/large_models/ply.html>

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [v.in.ply source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.ply) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.ply))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
