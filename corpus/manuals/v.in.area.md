<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.area*** - Checks if the input vector map (geometry type is points or polygons) is partly located inside a given area.

## KEYWORDS

[vector](vector.html), [overlay](topic_overlay.html)

## SYNOPSIS

<div id="name">

**v.in.area**  

</div>

**v.in.area --help**  

<div id="synopsis">

**v.in.area** \[-**e**\] **map**=*name* **area**=*name* \[**type**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Throw error, if input map does not overlap with area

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

**map**=*name* **\[required\]**  
Name of input vector map

Input vector map to check

**area**=*name* **\[required\]**  
Name of input vector map

Input area vector map

**type**=*string\[,*string*,...\]*  
Feature type of input vector map

Options: *point, area, auto*

Default: *auto*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.area* checks if the input vector map is partly inside a given area.

## <span id="see-also">SEE ALSO</span>

*[v.what.vect](https://grass.osgeo.org/grass-stable/manuals/v.what.vect.html), [v.overlay](https://grass.osgeo.org/grass-stable/manuals/v.overlay.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [v.in.area source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/v.in.area) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/v.in.area))

Latest change: Friday Nov 13 07:50:00 2026 in commit: 3e0a5b09a8b3c5c80ea5e7f5d82d7532dced54b7

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
