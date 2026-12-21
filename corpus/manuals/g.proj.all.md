<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.proj.all*** - Reprojects raster and vector maps from given location and mapset to current mapset.

## KEYWORDS

[general](general.html), [projection](topic_projection.html), [transformation](keywords.html#transformation)

## SYNOPSIS

<div id="name">

**g.proj.all**  

</div>

**g.proj.all --help**  

<div id="synopsis">

**g.proj.all** \[-**rzo**\] **location**=*name* **mapset**=*name* \[**dbase**=*path*\] \[**method**=*string*\] \[**resolution**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use current region instead of maps bounds

**-z**  
Assume z coordinate is ellipsoidal height and transform if possible

3D vector maps only

**-o**  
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

**location**=*name* **\[required\]**  
Location containing input raster map

**mapset**=*name* **\[required\]**  
Name of mapset (default: current search path)

Mapset containing input raster map

**dbase**=*path*  
Path to GRASS database of input location

**method**=*string*  
Interpolation method to use

Options: *nearest, linear, cubic, lanczos, linear_f, cubic_f, lanczos_f*

Default: *nearest*

**nearest**: nearest neighbor

**linear**: linear interpolation

**cubic**: cubic convolution

**lanczos**: lanczos filter

**linear_f**: linear interpolation with fallback

**cubic_f**: cubic convolution with fallback

**lanczos_f**: lanczos filter with fallback

**resolution**=*float*  
Resolution of output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.proj.all* reprojects all raster and vector maps from given location and mapset to the current mapset. If flag `r` is set, current computational region is used for raster maps reprojection. Otherwise, each raster map is reprojected to its bounds, ignoring computational region in the current mapset. Modules [r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html) and [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html) are used for reprojecting.

## <span id="example">EXAMPLE</span>

This example reprojects raster maps (with resolution 50 map units) and vector maps from mapset 'landsat' of 'nc_spm_08' location to the current mapset.

<div class="code">

    g.proj.all resolution=50 location=nc_spm_08 mapset=landsat

</div>

## <span id="see-also">SEE ALSO</span>

*[r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## <span id="authors">AUTHORS</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/),  
Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [g.proj.all source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.proj.all) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.proj.all))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
