<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.vol.idw*** - Interpolates point data to a 3D raster map using Inverse Distance Weighting (IDW) algorithm.

## KEYWORDS

[vector](vector.html), [Volume](topic_Volume.html), [voxel](keywords.html#voxel), [interpolation](keywords.html#interpolation), [IDW](keywords.html#IDW)

## SYNOPSIS

<div id="name">

**v.vol.idw**  

</div>

**v.vol.idw --help**  

<div id="synopsis">

**v.vol.idw** **input**=*name* \[**layer**=*string*\] **output**=*name* **column**=*name* **npoints**=*count* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input 3D vector points map

**layer**=*string*  
Number of vector layer field attribute to use for calculation

Default: *1*

**output**=*name* **\[required\]**  
Name for output 3D raster map

**column**=*name* **\[required\]**  
Name of attribute column (data type must be numeric)

**npoints**=*count* **\[required\]**  
Number of interpolation points

Default: *12*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.vol.idw* fills a RASTER3D raster volume matrix with interpolated values generated from a set of irregularly spaced data points using numerical approximation (weighted averaging) techniques. The interpolated value of a tile is determined by values of nearby data points and the distance of the cell from those input points. In comparison with other methods, numerical approximation allows representation of more complex volumes (particularly those with anomalous features), restricts the spatial influence of any errors, and generates the interpolated volume from the data points.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.vol.idw input=map output=rastermap3d column=col_name npoints=36

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html), [v.in.db](https://grass.osgeo.org/grass-stable/manuals/v.in.db.html), [v.surf.idw](https://grass.osgeo.org/grass-stable/manuals/v.surf.idw.html), [v.vol.rst](https://grass.osgeo.org/grass-stable/manuals/v.vol.rst.html), [v.to.rast3](https://grass.osgeo.org/grass-stable/manuals/v.to.rast3.html)*

## <span id="author">AUTHOR</span>

Jaro Hofierka, Department of Geography and Regional Development, University of Presov, Presov, Slovakia, <hofierka@geomodel.sk>  

Modifications for raster3d library and vector format:  
Noortheen Raja J, Institute of Remote Sensing, College of Engineering, Guindy, Anna University, India. <jnoortheen@gmail.com>

## SOURCE CODE

Available at: [v.vol.idw source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.vol.idw) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.vol.idw))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
