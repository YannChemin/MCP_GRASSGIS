<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.area*** - Calculates area of clumped areas and remove areas smaller or greater than given threshold.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [area](keywords.html#area)

## SYNOPSIS

<div id="name">

**r.area**  

</div>

**r.area --help**  

<div id="synopsis">

**r.area** \[-**b**\] **input**=*name* **output**=*name* \[**lesser**=*integer*\] \[**greater**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Binary output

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
Name of cell category map, e.g., maps created with r.clump

**output**=*name* **\[required\]**  
Name of output raster with categories representing area size (in cells)

**lesser**=*integer*  
Remove areas with number of cells lower than given value (0 for none):

Default: *0*

**greater**=*integer*  
Remove areas with number of cells greater than given value (-1 for none):

Default: *-1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Module r.area reclassifies raster areas (created typically with [r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html)) to values representing their size (in cells). Additionally, it can be used to remove areas smaller or greater than a threshold.

## <span id="note">NOTE</span>

If areas belonging to a certain category are not continuous every area belonging to the same category has the same area value.

## <span id="see-also">SEE ALSO</span>

*[r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.reclass.area](https://grass.osgeo.org/grass-stable/manuals/r.reclass.area.html)*

## <span id="author">AUTHOR</span>

Jarek Jasiewicz

## SOURCE CODE

Available at: [r.area source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.area) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.area))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
