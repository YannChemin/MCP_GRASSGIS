<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.convert*** - Imports older versions of GRASS vector maps.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [conversion](keywords.html#conversion)

## SYNOPSIS

<div id="name">

**v.convert**  

</div>

**v.convert --help**  

<div id="synopsis">

**v.convert** **input**=*name* \[**output**=*name*\] \[**endian**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name*  
Name for output vector map

**endian**=*string*  
Endian of input vector map

Options: *big, little*

Default: *big*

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

*v.convert* converts GRASS 5.0/5.3/5.4 vectors into 5.7/6.x vectors.

## <span id="notes">NOTES</span>

Vector maps from 5.0/5.3/5.4 and 5.7/6.x do not interfere. They are stored in different directories, so you can use the same names. Old vector maps can be listed with *g.list oldvect*.

If you need to convert back from 5.7/6.x into the 5.0/5.3/5.4 vector format, use *v.out.ogr* (to SHAPE format) and then *v.in.shape* in the old GRASS program. Alternatively use "*v.out.ascii -o*" and *v.in.ascii*.

As this GRASS version uses SQL for attribute management, there are some [SQL restrictings concerning the file names](sql.html).

Missing centroids can be added with *v.category*.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.convert in=vectormap_from_50 out=vectormap_60

</div>

## <span id="see-also">SEE ALSO</span>

[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html), [v.convert.all](https://grass.osgeo.org/grass-stable/manuals/v.convert.all.html), [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html), [v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html)

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.convert source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.convert) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.convert))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
