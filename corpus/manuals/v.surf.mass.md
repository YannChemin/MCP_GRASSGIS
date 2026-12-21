<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.surf.mass*** - Performs mass-preserving area interpolation.

## KEYWORDS

[vector](vector.html), [surface](topic_surface.html), [interpolation](keywords.html#interpolation), [pycnophylactic interpolation](keywords.html#pycnophylactic%20interpolation)

## SYNOPSIS

<div id="name">

**v.surf.mass**  

</div>

**v.surf.mass --help**  

<div id="synopsis">

**v.surf.mass** \[-**z**\] **input**=*name* \[**weight**=*name*\] \[**layer**=*string*\] \[**column**=*name*\] **output**=*name* \[**iterations**=*integer*\] \[**threshold**=*float*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Use centroid z coordinates for approximation (3D vector maps only)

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
Name of input vector area map

Or data source for direct OGR access

**weight**=*name*  
Name of optional weighing raster map

Name of input raster map

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name*  
Name of attribute column with values to approximate

**output**=*name* **\[required\]**  
Name for output raster map

**iterations**=*integer*  
Maximum number of iterations

Default: *100*

**threshold**=*float*  
Threshold for iterations

Default: *1e-8*

**memory**=*integer*  
Maximum memory to be used for raster output (in MB)

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#pycnophylactic-interpolation-of-voronoi-triangles-using-annual%0Aprecipitation-in-the-north-carolina-sample-data" class="toc">Pycnophylactic interpolation of Voronoi triangles using annual precipitation in the North Carolina sample data</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.surf.mass* creates a raster surface from vector areas, preserving the value of the area attribute. For example, if the selected area attibute is the population count, the sum of all pixel values in a given area is equal to the area's population count.

## <span id="notes">NOTES</span>

The current region needs to be prepared with [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), choosing a resolution such that the smallest area is covered by at least four pixels. The current region should be completely inside the bounding box of the vector.

## <span id="example">EXAMPLE</span>

### Pycnophylactic interpolation of Voronoi triangles using annual precipitation in the North Carolina sample data

(see below for screenshots of the results)

<div class="code">

    # setting the region
    g.region -p raster=elev_state_500m

    # create Voronoi diagram based on meteorological stations
    v.voronoi input=precip_30ynormals output=precip_annual

    # List of attributes for the vector precip_annual
    v.info -c precip_annual

    # v.surf.mass converts attributes to density, but rainfall is
    # typically measured in mm which is the same for all cells in the
    # same input area, thus:
    # new column for area size and adjusted precipitation
    v.db.addcolumn map=precip_annual \
         column="area double precision, prec_adj double precision"
    v.to.db map=precip_annual column=area option=area units=meters

    # Getting the size of the smallest area
    v.db.univar precip_annual column=area

    # The smallest area with some population is 1.20789e+08 square meters
    # and with a resolution of 5000 meters covered by appr. four pixels
    # (depending on the shape of the area). Adjust region for that:
    g.region res=5000 -ap

    # adjust precipitation values: multiply by area size, dived by pixel size
    v.db.update map=precip_annual column=prec_adj \
         qcolumn="annual * area / 25000000"

    # mass-preserving area interpolation
    v.surf.mass input=precip_annual output=precip_annual_pycno column=prec_adj iterations=200

    # rasterize Voronoi diagram for comparison
    v.to.rast precip_annual out=precip_annual_voronoi type=area use=attr attrcolumn=annual

    # verify results
    d.mon wx0
    d.rast.leg precip_annual_voronoi
    d.rast.leg precip_annual_pycno

</div>

<img src="v_surf_mass_voronoi.png" data-border="0" />  
*Annual precipitation (30 years avg.) of North Carolina shown as Voronoi diagram based on meteorological stations (perspective view in NVIZ).* <img src="v_surf_mass_pycno.png" data-border="0" />  
*Smooth Pycnophylactic Interpolation of annual precipitation (30 years avg.) of North Carolina using the Voronoi diagram map based on meteorological stations (perspective view in NVIZ).*

## <span id="references">REFERENCES</span>

Tobler WR. 1979. Smooth Pycnophylactic Interpolation for Geographical Regions. Journal of the American Statistical Association, 74 (367): 519-530 ([PDF](https://people.geog.ucsb.edu/~kclarke/Geography232/Pycno.pdf)).

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [v.surf.mass source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.surf.mass) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.surf.mass))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
