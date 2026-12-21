<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.convert.all*** - Converts all older versions of GRASS vector maps in current mapset to current format.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [conversion](keywords.html#conversion)

## SYNOPSIS

<div id="name">

**v.convert.all**  

</div>

**v.convert.all --help**  

<div id="synopsis">

**v.convert.all** \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

*v.convert.all* converts all GRASS 5.0/5.3/5.4 vectors in the current mapset into GRASS 7 vectors.

## <span id="notes">NOTES</span>

Vector maps from 5.0/5.3/5.4 and 7 do not interfere. They are stored in different directories, so the same names can be kept. Old vector maps can be listed with *g.list oldvect*.

To convert back from 7 to 6 vector format, use *v.build* in GRASS 6.

To convert back from 6.0 into the 5.0/5.3/5.4 vector format, use *v.out.ogr* (to SHAPE format) and then *v.in.shape* in the old GRASS program.

As this GRASS version uses SQL for attribute management, there are some [SQL restrictings concerning the file names](sql.html). This script changes dots (e.g. "foo.bar") in old vector map names into underline(s) (e.g. "foo_bar").

## <span id="example">EXAMPLE</span>

To convert all old vector maps in the current mapset to the new vector format:

<div class="code">

    v.convert.all

</div>

## <span id="see-also">SEE ALSO</span>

*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [v.convert](https://grass.osgeo.org/grass-stable/manuals/v.convert.html), [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html)*

## <span id="author">AUTHOR</span>

Markus Neteler, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.convert.all source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.convert.all) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.convert.all))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
