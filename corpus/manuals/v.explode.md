<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.explode*** - "Explode" polylines, splitting them to separate lines (uses v.split + v.category)

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [vector](keywords.html#vector), [symbology](keywords.html#symbology)

## SYNOPSIS

<div id="name">

**v.explode**  

</div>

**v.explode --help**  

<div id="synopsis">

**v.explode** **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name*  
Name of output vector map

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

*v.explode* "explode" polylines, splitting them to separate lines.

## <span id="notes">NOTES</span>

Module is a simple wrapper to *v.split* + *v.category*.

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.explode input=polylines output=lines

</div>

## <span id="see-also">SEE ALSO</span>

*[v.split](https://grass.osgeo.org/grass-stable/manuals/v.split.html), [v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html)*

## <span id="author">AUTHOR</span>

Alexander Muriy (IEG RAS, Moscow)

## SOURCE CODE

Available at: [v.explode source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.explode) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.explode))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
