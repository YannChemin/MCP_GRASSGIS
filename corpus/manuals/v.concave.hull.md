<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.concave.hull*** - Creates a concave hull around points.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [alpha shape](keywords.html#alpha%20shape)

## SYNOPSIS

<div id="name">

**v.concave.hull**  

</div>

**v.concave.hull --help**  

<div id="synopsis">

**v.concave.hull** **input**=*name* **output**=*name* \[**threshold**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Input points

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output vector map

**threshold**=*float*  
Lower values make the hull more concave

Options: *0-10*

Default: *7*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#creating-a-convex-and-a-concave-hull" class="toc">Creating a convex and a concave hull</a>
  - <a href="#creating-alpha-shapes" class="toc">Creating Alpha shapes</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.concave.hull* creates a concave hull around points. Contrary to a convex hull, a concave hull can describe the shape of a point cloud.

## <span id="examples">EXAMPLES</span>

### <span id="creating-a-convex-and-a-concave-hull">Creating a convex and a concave hull</span>

Creating a convex and a concave hull around schools_wake in the North Carolina sample dataset:

<div class="code">

    v.hull in=schools_wake out=schools_wake_convex
    v.concave.hull in=schools_wake out=schools_wake_concave

</div>

Convex hull around schools:

<img src="v_concave_convex.png" data-border="1" alt="convex hull" />

Concave hull around schools:

<img src="v_concave_concave.png" data-border="1" alt="concave hull" />

### <span id="creating-alpha-shapes">Creating Alpha shapes</span>

Alpha shapes around points (left: threshold=8; right: threshold=0.5):

<img src="v_concave_alpha_8.png" data-border="1" alt="Alpha shape threshold=8" />   <img src="v_concave_alpha_0_5.png" data-border="1" alt="Alpha shape threshold=0.5" />

## <span id="see-also">SEE ALSO</span>

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html), [v.buffer,](https://grass.osgeo.org/grass-stable/manuals/v.buffer.html), [v.kernel](https://grass.osgeo.org/grass-stable/manuals/v.kernel.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [v.concave.hull source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.concave.hull) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.concave.hull))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
