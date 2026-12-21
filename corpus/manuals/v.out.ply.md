<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.ply*** - Exports a vector map to a PLY file.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [ply](keywords.html#ply)

## SYNOPSIS

<div id="name">

**v.out.ply**  

</div>

**v.out.ply --help**  

<div id="synopsis">

**v.out.ply** \[-**r**\] **input**=*name* \[**layer**=*string*\] \[**output**=*name*\] \[**columns**=*name*\[,*name*,...\]\] \[**dp**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Only export points falling within current 3D region (points mode)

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
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**output**=*name*  
Name for output PLY file

'-' for standard output

Default: *-*

**columns**=*name\[,*name*,...\]*  
Name of attribute column(s) to be exported

**dp**=*integer*  
Number of significant digits (floating point only)

Options: *0-32*

Default: *6*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.out.ply* converts a GRASS vector map in binary format to an ASCII file in PLY format. Currently supported is points export only. *v.out.ply* is designed for large point clouds and fairly fast if only coordinates are exported. The export of attributes with the option **columns** can slow down the export considerably.

If the **output** parameter is not given then the coordinates of any *point* data within the vector map is sent to stdout.

## <span id="references">REFERENCES</span>

<https://paulbourke.net/dataformats/ply>  
<https://sites.cc.gatech.edu/projects/large_models/ply.html>

## <span id="see-also">SEE ALSO</span>

*[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [v.in.ply](v.in.ply.html)*

## <span id="author">AUTHOR</span>

Markus Metz  
based on [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html)

## SOURCE CODE

Available at: [v.out.ply source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.out.ply) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.out.ply))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
