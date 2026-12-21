<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.area.weigh*** - Rasterize vector areas using weights

## KEYWORDS

[vector](vector.html), [interpolation](topic_interpolation.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**v.area.weigh**  

</div>

**v.area.weigh --help**  

<div id="synopsis">

**v.area.weigh** **vector**=*name* \[**layer**=*string*\] \[**column**=*name*\] **weight**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**vector**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name*  
Name of attribute column to use as area values (must be numeric)

**weight**=*name* **\[required\]**  
Name of input raster with weights per cell

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.area.weigh* rasterizes vector areas using known cell weights. In the output raster, the sum off all cells falling into a given area is identical to the area attribute value used to rasterize the area.

*v.area.weigh* can add spatial detail to larger areas, if more detailed information is available from other sources. For example, population counts are typically available for administrative areas such as provinces, counties or countries. At the same time, the location of urban areas might be known and can be used to refine spatial detail using *v.area.weigh*.

## <span id="see-also">SEE ALSO</span>

*[v.surf.mass](v.surf.mass.html) addon, [r.area.createweight](r.area.createweight.html) addon, [v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html), [r.stats.zonal](https://grass.osgeo.org/grass-stable/manuals/r.stats.zonal.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [v.area.weigh source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.area.weigh) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.area.weigh))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
