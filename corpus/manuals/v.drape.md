<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.drape*** - Converts 2D vector features to 3D by sampling of elevation raster map.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [sampling](keywords.html#sampling), [3D](keywords.html#3D), [surface information](keywords.html#surface%20information)

## SYNOPSIS

<div id="name">

**v.drape**  

</div>

**v.drape --help**  

<div id="synopsis">

**v.drape** **input**=*name* \[**layer**=*string*\] \[**cats**=*range*\] \[**where**=*sql_query*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* **elevation**=*name* \[**method**=*string*\] \[**scale**=*float*\] \[**null_value**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

Or data source for direct OGR access

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid*

Default: *point,line,boundary,centroid*

**output**=*name* **\[required\]**  
Name for output vector map

**elevation**=*name* **\[required\]**  
Elevation raster map for height extraction

**method**=*string*  
Sampling interpolation method

Options: *nearest, bilinear, bicubic*

Default: *nearest*

**nearest**: Nearest-neighbor interpolation

**bilinear**: Bilinear interpolation

**bicubic**: Bicubic interpolation

**scale**=*float*  
Scale factor sampled raster values

Default: *1.0*

**null_value**=*float*  
Height for sampled raster NULL values

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#povray-example" class="toc">POVRAY example</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.drape* converts 2D/3D vector data into 3D vector format via sampling of an elevation surface. Three sampling algorithms adapted from *[v.sample](v.sample.html)* were incorporated into this module: nearest neighbor, bilinear, and cubic convultion.

*v.drape* will skip vector features outside of current computational region or where raster map has NULL value. It's possible to include all vector features by specifying height value that will be assigned to verticles whose values can not be determined from raster map.

## <span id="notes">NOTES</span>

Additional vertices can be added to the input 2D vector map with *[v.split](v.split.html)*.

The module can be used in conjunction with *[v.out.pov](v.out.pov.html)* and *[r.out.pov](r.out.pov.html)* to export a complete set of vector and raster data for display in [POVRAY](http://www.povray.org/).

## <span id="examples">EXAMPLES</span>

Spearfish example:

<div class="code">

    v.drape in=roads elevation=elevation.10m method=bilinear out=roads3d
    v.info roads3d

</div>

Create 3D vector roads map containing only "unimproved" roads. Set road height to 1000 m for all parts without height information.

<div class="code">

    v.drape input=roads type=line elevation=elevation.dem output=roads_3d \
            method=nearest scale=1.0 where='cat=5' layer=1 null_value=1000

</div>

### <span id="povray-example">POVRAY example</span>

<div class="code">

    #export the vector data
    v.drape in=roads out=roads3d elevation=elevation.10m
    v.out.pov roads3d out=roads3d.pov
    #export the raster data
    r.out.pov elevation.10m tga=elevation.tga
    r.out.png landcover.30m out=landcover30m.png

    # now write a complete povray-script and launch povray

</div>

## <span id="see-also">SEE ALSO</span>

*[v.extrude](v.extrude.html), [v.to.3d](v.to.3d.html), [r.out.pov](r.out.pov.html), [v.in.region](v.in.region.html), [v.out.pov](v.out.pov.html), [v.overlay](v.overlay.html), [v.split](v.split.html), [v.what.rast](v.what.rast.html)*

## <span id="authors">AUTHORS</span>

Dylan Beaudette, University of California at Davis.  
Updated for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.drape source code](https://github.com/OSGeo/grass/tree/main/vector/v.drape) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.drape))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
