<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.lines*** - Imports ASCII x,y\[,z\] coordinates as a series of lines.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [line](keywords.html#line), [point](keywords.html#point)

## SYNOPSIS

<div id="name">

**v.in.lines**  

</div>

**v.in.lines --help**  

<div id="synopsis">

**v.in.lines** \[-**z**\] **input**=*name* **output**=*name* \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Create a 3D line from 3 column data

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
Name of input file (or "-" to read from stdin)

**output**=*name* **\[required\]**  
Name for output vector map

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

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

Imports a stream of ASCII x,y\[,z\] coordinates as a line or series of lines.

## <span id="notes">NOTES</span>

Input ASCII coordinates are simply a series of "x y" data points. Lines are separated by a row containing "`NaN NaN`".

The user can import 3D lines by providing 3 columns of data in the input stream and using the **-z** flag.

This script is a simple wrapper around the *v.in.mapgen* module.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.in.lines in=- out=two_lines separator=, <<EOF
    167.846717,-46.516653
    167.846663,-46.516645
    167.846656,-46.516644
    167.846649,-46.516644
    167.846642,-46.516643
    NaN,NaN
    167.846520,-46.516457
    167.846528,-46.516461
    167.846537,-46.516464
    167.846535,-46.516486
    167.846544,-46.516489
    167.846552,-46.516493
    EOF

</div>

## <span id="see-also">SEE ALSO</span>

*[d.graph](d.graph.html), [v.centroids](v.centroids.html), [v.in.ascii](v.in.ascii.html), [v.in.mapgen](v.in.mapgen.html), [v.in.region](v.in.region.html), [v.out.ascii](v.out.ascii.html), [r.in.poly](r.in.poly.html)*

## <span id="author">AUTHOR</span>

Hamish Bowman  
Dunedin, New Zealand

## SOURCE CODE

Available at: [v.in.lines source code](https://github.com/OSGeo/grass/tree/main/scripts/v.in.lines) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.in.lines))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
