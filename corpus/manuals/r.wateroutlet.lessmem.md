<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.wateroutlet.lessmem*** - Creates watershed basins from a drainage direction map.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [watershed](keywords.html#watershed)

## SYNOPSIS

<div id="name">

**r.wateroutlet.lessmem**  

</div>

**r.wateroutlet.lessmem --help**  

<div id="synopsis">

**r.wateroutlet.lessmem** **input**=*name* **output**=*name* **coordinates**=*east,north* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input drainage direction map

**output**=*name* **\[required\]**  
Name for output watershed basin map

**coordinates**=*east,north* **\[required\]**  
Coordinates of outlet point

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.wateroutlet.lessmem* is a modified version of *[r.water.outlet](https://grass.osgeo.org/grass-stable/manuals/r.water.outlet.html)* and requires about one third of memory compared to the original module. Input drainage direction information is stored as 4-bit segments in the buffer and output basin result is stored as 1-bit data. Because of heavy bitwise operations, there may be some performance penalty depending on the size of the input map. Other than memory management, this module uses the same interface and algorithm in *[r.water.outlet](https://grass.osgeo.org/grass-stable/manuals/r.water.outlet.html)*, so please refer to *[r.water.outlet](https://grass.osgeo.org/grass-stable/manuals/r.water.outlet.html)* for more details.

## <span id="see-also">SEE ALSO</span>

*[r.water.outlet](https://grass.osgeo.org/grass-stable/manuals/r.water.outlet.html)*

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com)  
based on [r.water.outlet](https://grass.osgeo.org/grass-stable/manuals/r.water.outlet.html)

## SOURCE CODE

Available at: [r.wateroutlet.lessmem source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.wateroutlet.lessmem) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.wateroutlet.lessmem))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
