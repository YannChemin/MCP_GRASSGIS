<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.region.area*** - Computes the current region extent or the size of the map in square meters and compares it with the user defined maximum.

## KEYWORDS

[general](general.html), [area](topic_area.html), [vector](keywords.html#vector)

## SYNOPSIS

<div id="name">

**g.region.area**  

</div>

**g.region.area --help**  

<div id="synopsis">

**g.region.area** \[-**t**\] \[**map**=*name*\] \[**maximum**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Do not throw error, if region area is greater than the maximum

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

**map**=*name*  
Name of input vector map

Input vector map to compute the area, if not set the current region is used

**maximum**=*float*  
Maximum area in sqm for comparison

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.region.area* converts the current region extent or the size of the map to a vector area and computes the area in sqm. If **maximum** is set, the script checks if the region area is less than the given maximum.

## <span id="see-also">SEE ALSO</span>

*[v.in.region](v.in.region.html), [v.to.db](v.to.db.html)*

## <span id="authors">AUTHORS</span>

Anika Weinmann and Guido Riembauer, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [g.region.area source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/g.region.area) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/g.region.area))

Latest change: Wednesday Oct 28 17:29:22 2026 in commit: afaa7c487505269008f0092c5bf870ed589154c3

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
