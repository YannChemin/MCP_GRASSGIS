<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.region*** - Sets the boundary definitions for a raster map.

## KEYWORDS

[raster](raster.html), [metadata](topic_metadata.html), [geometry](keywords.html#geometry)

## SYNOPSIS

<div id="name">

**r.region**  

</div>

**r.region --help**  

<div id="synopsis">

**r.region** \[-**cda**\] **map**=*name* \[**region**=*name*\] \[**raster**=*name*\] \[**vector**=*name*\] \[**n**=*value*\] \[**s**=*value*\] \[**e**=*value*\] \[**w**=*value*\] \[**align**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Set from current region

**-d**  
Set from default region

**-a**  
Auto-adjustment for lat/lon

Attempt to fix small precision errors in resolution and extents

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
Name of raster map to change

**region**=*name*  
Set region from named region

**raster**=*name*  
Set region to match this raster map

**vector**=*name*  
Name of vector map

Set region to match this vector map

**n**=*value*  
Value for the northern edge

**s**=*value*  
Value for the southern edge

**e**=*value*  
Value for the eastern edge

**w**=*value*  
Value for the western edge

**align**=*name*  
Raster map to align to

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

The *r.region* program allows the user to manage the boundaries of a raster map. These boundaries can be set by the user directly and/or set from a region definition file (stored under the `windows` directory in the user's current mapset), a raster or vector map, or a 3dview file.

The **align** parameter sets the current resolution equal to that of the named raster map, and align the boundaries to a row and column edge in the named map. Alignment only moves the existing boundaries outward to the edges of the next nearest cell in the named raster map -- not to the named map's edges. To perform the latter function, use the **raster=***name* option.

## <span id="notes">NOTES</span>

After all updates have been applied, the raster map's resolution settings are recomputed from the boundaries and the number of rows and columns in the raster map.

The n=*value* may also be specified as a function of its current value: n=n+*value* increases the current northing, while n=n-*value* decreases it. This is also true for s=*value*, e=*value*, and w=*value*.

## <span id="examples">EXAMPLES</span>

Assign absolute coordinates to map:

<div class="code">

    r.region map=mymap n=220750 s=220000 w=638300 e=639000

</div>

Shift map (using offset, here by +100 map units in the NS direction, -50 in the EW direction):

<div class="code">

    r.region map=mymap n=n+100 e=e-50 w=w-50 s=s+100

</div>

## <span id="see-also">SEE ALSO</span>

*[r.support](r.support.html), [g.region](g.region.html), [v.transform](v.transform.html)*

## <span id="author">AUTHOR</span>

Glynn Clements  
Based upon *g.region*

## SOURCE CODE

Available at: [r.region source code](https://github.com/OSGeo/grass/tree/main/raster/r.region) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.region))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
