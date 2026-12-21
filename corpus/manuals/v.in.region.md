<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.region*** - Creates a vector polygon from the current region extent.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html)

## SYNOPSIS

<div id="name">

**v.in.region**  

</div>

**v.in.region --help**  

<div id="synopsis">

**v.in.region** \[-**d**\] **output**=*name* \[**type**=*string*\] \[**cat**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Densify lines using region resolution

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

**output**=*name* **\[required\]**  
Name for output vector map

**type**=*string*  
Select type: line or area

Options: *line, area*

Default: *area*

**cat**=*integer*  
Category value

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.region* creates a new vector map from current region extent.

If the output of *v.in.region* is to be used for raster reprojection, the **-d** flag should be used after setting the region to the raster map to be reprojected with *[r.proj](r.proj.html)*.

## <span id="example">EXAMPLE</span>

The example is based on the North Carolina sample data. To create a bounding box vector map based on a raster map, the computational region is first set to the raster map. Then a vector bounding box is created based on the actual computational region (in this case precisely reflecting the pixel geometry of the raster map), resulting in a new vector polygon:

<div class="code">

    g.region raster=soils_Kfactor -p
    v.in.region output=soils_Kfactor_bbox
    v.info map=soils_Kfactor_bbox

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.proj](r.proj.html), [v.info](v.info.html)*

## <span id="author">AUTHOR</span>

Radim Blazek

## SOURCE CODE

Available at: [v.in.region source code](https://github.com/OSGeo/grass/tree/main/vector/v.in.region) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.in.region))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
