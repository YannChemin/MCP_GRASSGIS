<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.svg*** - Exports a vector map to SVG file.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**v.out.svg**  

</div>

**v.out.svg --help**  

<div id="synopsis">

**v.out.svg** **input**=*name* \[**layer**=*string*\] **output**=*name* **type**=*string* \[**precision**=*integer*\] \[**attribute**=*name*\[,*name*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for SVG output file

**type**=*string* **\[required\]**  
Output type

Defines which feature-type will be extracted

Options: *poly, line, point*

Default: *poly*

**precision**=*integer*  
Coordinate precision

Default: *6*

**attribute**=*name\[,*name*,...\]*  
Attribute(s) to include in output SVG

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

*v.out.svg* converts GRASS vector data to SVG (Scalable Vector Graphics) code notation. In particular, it

- converts GRASS line, boundary, area, point, centroid objects to SVG \<path /\>, \<circle /\> elements,
- reduces coordinate precision in SVG-output to save bandwidth,
- extracts GRASS attributes to gg:name="value" attributes.

The *precision* parameter controls the number of decimals for coordinates output (*precision=0* corresponds to integer precision in the output SVG file).

## <span id="example">EXAMPLE</span>

Export **polygons** from GRASS vector map soils (Spearfish sample data) to SVG format:

<div class="code">

    v.out.svg input=soils output=/tmp/output.svg type=poly

</div>

Export **lines** from GRASS vector map t_hydro (Spearfish sample data) to SVG format, set coordinate precision to 0:

<div class="code">

    v.out.svg input=t_hydro output=/tmp/output.svg type=line precision=0

</div>

Export **points** from GRASS vector map archsites (Spearfish sample data) to SVG format, include attribute **str1** (name):

<div class="code">

    v.out.svg input=archsites output=/tmp/output.svg type=point precision=0 attrib=str1

</div>

## <span id="references">REFERENCES</span>

- [Module v.out.svg at svg.cc](http://svg.cc/grass/index.html)
- [SVG (Scalable Vector Graphics) at w3c.org](http://www.w3.org/Graphics/SVG/)

## <span id="see-also">SEE ALSO</span>

*[v.out.ogr](v.out.ogr.html)*

## <span id="author">AUTHOR</span>

Klaus Foerster (klaus svg.cc), Innsbruck, Austria

## SOURCE CODE

Available at: [v.out.svg source code](https://github.com/OSGeo/grass/tree/main/vector/v.out.svg) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.out.svg))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
