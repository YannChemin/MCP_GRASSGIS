<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.tin.to.rast*** - Converts (rasterize) a TIN map into a raster map

## KEYWORDS

[vector](vector.html), [raster](topic_raster.html), [TIN](keywords.html#TIN), [conversion](keywords.html#conversion)

## SYNOPSIS

<div id="name">

**v.tin.to.rast**  

</div>

**v.tin.to.rast --help**  

<div id="synopsis">

**v.tin.to.rast** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input TIN map

Name of input TIN map

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.tin.to.rast* converts (rasterizes) a TIN map into a raster map.

## <span id="example">EXAMPLE</span>

Example of *v.tin.to.rast* usage (North Carolina sample data set). Preparation of a TIN (Delaunay triangulation) from geodetic points, then rasterization of the TIN:

<div class="code">

    # work on a copy of the original geodetic points map
    g.copy vector=geodetic_pts,mygeodetic_pts

    # data preparation: convert z-values from string to double format
    v.db.addcolumn map=mygeodetic_pts columns="Z_VALUE_D double precision"
    v.db.update map=mygeodetic_pts column=Z_VALUE_D qcolumn=Z_VALUE

    # verify: should show identical z-values
    v.db.select map=mygeodetic_pts columns=cat,Z_VALUE,Z_VALUE_D

    # convert 2D vector point map to 3D based on attribute
    v.to.3d input=mygeodetic_pts output=mygeodetic_pts_3d column=Z_VALUE_D

    # create TIN
    v.delaunay input=mygeodetic_pts_3d output=mygeodetic_pts_3d_delaunay

    # rasterize TIN to 500m resolution raster map
    g.region vector=mygeodetic_pts_3d_delaunay res=500 -p
    v.tin.to.rast input=mygeodetic_pts_3d_delaunay output=mygeodetic_pts_3d_delaunay
    r.colors mygeodetic_pts_3d_delaunay color=srtm_plus

</div>

## <span id="see-also">SEE ALSO</span>

*[v.delaunay](https://grass.osgeo.org/grass-stable/manuals/v.delaunay.html)*

## <span id="authors">AUTHORS</span>

Antonio Alliegro, Alexander Muriy  
Example: Markus Neteler

## SOURCE CODE

Available at: [v.tin.to.rast source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.tin.to.rast) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.tin.to.rast))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
