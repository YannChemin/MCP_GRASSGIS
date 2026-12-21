<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.to.rast3*** - Converts 2D raster map slices to one 3D raster volume map.

## KEYWORDS

[raster](raster.html), [conversion](topic_conversion.html), [voxel](keywords.html#voxel)

## SYNOPSIS

<div id="name">

**r.to.rast3**  

</div>

**r.to.rast3 --help**  

<div id="synopsis">

**r.to.rast3** \[-**m**\] **input**=*name*\[,*name*,...\] **output**=*name* \[**tilesize**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Use 3D raster mask (if exists) with output map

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

**input**=*name\[,*name*,...\]* **\[required\]**  
2D raster maps which represent the slices

**output**=*name* **\[required\]**  
Name for output 3D raster map

**tilesize**=*integer*  
The maximum tile size in kilo bytes. Default is 32KB.

Default: *32*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1" class="toc">EXAMPLE 1</a>
  - <a href="#example-2" class="toc">EXAMPLE 2</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.to.rast3* converts 2D raster map(s) into one raster3D map. It is important to properly set the 3D region settings, especially number or layers and depth of layers. If the 2D and 3D region settings are different, the 2D resolution will be adjusted to the 3D resolution.

<img src="r.to.rast3.png" data-border="0" />  

|                        |
|------------------------|
| *How r.to.rast3 works* |

## <span id="notes">NOTES</span>

Every 2D raster map is copied as one slice to the raster3D map. Slices are counted from bottom to the top, so the bottom slice has to be number 1.  
  
If less number of 2D raster maps are provided than defined depths, the last given 2D map is used to fill up the remaining raster3D slices to the top.

## <span id="examples">EXAMPLES</span>

### <span id="example-1">EXAMPLE 1</span>

This example shows how to convert 6 maps into one 3D map with 6 layers.  

<div class="code">

    # Mapset data in dataset slovakia3d
    g.region raster=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 -p
    g.region b=0 t=600 tbres=100 res3=100 -p3
    r.to.rast3 input=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 output=new_3dmap

</div>

### <span id="example-2">EXAMPLE 2</span>

This example shows how to convert 3 maps into one 3D map with 6 layers.  

<div class="code">

    # Mapset data in dataset slovakia3d
    g.region b=0 t=600 tbres=100 res3=100 -p3
    r.to.rast3 input=prec_1,prec_2,prec_3 output=new_3dmap

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r3.to.rast](r3.to.rast.html), [r.to.rast3elev](r.to.rast3elev.html)*

## <span id="author">AUTHOR</span>

Soeren Gebbert

## SOURCE CODE

Available at: [r.to.rast3 source code](https://github.com/OSGeo/grass/tree/main/raster/r.to.rast3) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.to.rast3))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
