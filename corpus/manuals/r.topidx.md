<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.topidx*** - Creates a topographic index (wetness index) raster map from an elevation raster map.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [wetness](keywords.html#wetness), [topographic index](keywords.html#topographic%20index)

## SYNOPSIS

<div id="name">

**r.topidx**  

</div>

**r.topidx --help**  

<div id="synopsis">

**r.topidx** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input elevation raster map

**output**=*name* **\[required\]**  
Name for output topographic index raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.topidx* creates topographic index (wetness index), ln(a/tan(beta)), map from elevation map where

- a: the area of the hillslope per unit contour length that drains through any point,
- tan(beta): the local surface topographic slope (delta vertical) / (delta horizontal).

Input maps may have NULL values. For example, if you have a raster mask set for a watershed (using basin map from *r.water.outlet*), the following command will create a masked elevation map (belev):

<div class="code">

    r.mapcalc "belev = if(isnull(basin), basin, elev)"

</div>

*r.stats -Anc* prints out averaged statistics for topographic index.

Lat/long projects are not supported. If data is not projected, please create a new project with a projected coordinate reference system and reproject the data there. Please run *r.topidx* from that project.

## <span id="example">EXAMPLE</span>

Running the command below will generate the topographic index map shown in the figure:

<div class="code">

    g.region raster=elevation -p
    r.topidx input=elevation output=topidx_elevation

</div>

<div align="center" style="margin: 10px">

<img src="r_topidx.png" data-border="0" alt="r.topidx example" />  
*Figure: topographic index map derived from elevation map*

</div>

## <span id="references">REFERENCES</span>

Cho, H., 2000. GIS Hydrological Modeling System by Using Programming Interface of GRASS. Master's Thesis, Department of Civil Engineering, Kyungpook National University, Korea.

Moore, I.D., R.B. Grayson, and A.R. Ladson, 1991. Digital Terrain Modeling: A Review of Hydrological, Geomorphological, and Biological Applications. Hydrological Processes 5:3-30.

## <span id="see-also">SEE ALSO</span>

*[r.topmodel](r.topmodel.html), [r.water.outlet](r.water.outlet.html), [r.mapcalc](r.mapcalc.html)*  
[Known issues](http://idea.isnew.info/r.topidx.html)

## <span id="authors">AUTHORS</span>

[Huidae Cho](mailto:grass4u@gmail%20com)  
Hydro Laboratory, Kyungpook National University, South Korea

Based on GRIDATB.FOR by Keith Beven.

## SOURCE CODE

Available at: [r.topidx source code](https://github.com/OSGeo/grass/tree/main/raster/r.topidx) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.topidx))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
