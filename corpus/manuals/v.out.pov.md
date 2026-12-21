<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.pov*** - Converts GRASS x,y,z points to POV-Ray x,z,y format.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**v.out.pov**  

</div>

**v.out.pov --help**  

<div id="synopsis">

**v.out.pov** **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**size**=*string*\] \[**zmod**=*string*\] \[**objmod**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area, face, kernel*

Default: *point,line,area,face*

**output**=*name* **\[required\]**  
Name for output POV file

**size**=*string*  
Radius of sphere for points and tube for lines

May be also variable, e.g. grass_r.

Default: *10*

**zmod**=*string*  
This string is appended to each z coordinate. Examples: '\*10', '+1000', '\*10+100', '\*exaggeration'

**objmod**=*string*  
Object modifier (OBJECT_MODIFIER in POV-Ray documentation)

Example: "pigment { color red 0 green 1 blue 0 }"

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.out.pov* converts GRASS vector data to POV-Ray format (www.povray.com)

## <span id="example">EXAMPLE</span>

<div class="code">

    v.out.pov input=vector3d output=vector3d.pov objmod="pigment { color red 0 green 1 blue 0 }"

</div>

The generated file can be included in an existing .pov file with the following statement:

<div class="code">

    #include "vector3d.pov"

</div>

## <span id="references">REFERENCES</span>

[POV-Ray](http://www.povray.com)

## <span id="see-also">SEE ALSO</span>

*[r.out.pov](r.out.pov.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.out.pov source code](https://github.com/OSGeo/grass/tree/main/vector/v.out.pov) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.out.pov))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
