<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.hydrodem*** - Hydrological conditioning, sink removal

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html)

## SYNOPSIS

<div id="name">

**r.hydrodem**  

</div>

**r.hydrodem --help**  

<div id="synopsis">

**r.hydrodem** \[-**afc**\] **input**=*name* \[**depression**=*name*\] \[**memory**=*integer*\] **output**=*name* **mod**=*integer* **size**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Remove all sinks.

By default only minor corrections are done to the DEM and the result will not be 100% hydrologically correct.Use this flag to override default.

**-f**  
Fill sinks.

By default a least impact approach is used to modify the DEM.Use this flag to force filling of sinks.

**-c**  
Carve out of sinks.

By default a least impact approach is used to modify the DEM.Use this flag to force carving out of sinks.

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
Elevation map

Elevation map to be hydrologically corrected

**depression**=*name*  
Depression map

Map indicating real depressions that must not be modified

**memory**=*integer*  
Maximum memory to be used in MB

Default: *300*

**output**=*name* **\[required\]**  
Name of hydrologically conditioned raster map

**mod**=*integer* **\[required\]**  
Only remove sinks requiring not more than \<mod\> cell modifications.

Default: *4*

**size**=*integer* **\[required\]**  
Only remove sinks not larger than \<size\> cells.

Default: *4*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.hydrodem* applies hydrological conditioning (sink removal) to a required input *elevation* map. If the conditioned elevation map is going to be used as input elevation for *r.watershed*, only small sinks should be removed and the amount of modifications restricted with the **mod** option. For other modules such as *r.terraflow* or third-party software, full sink removal is recommended.

## <span id="options">OPTIONS</span>

**input**  
Input map, required: Digital elevation model to be corrected. Gaps in the elevation map that are located within the area of interest should be filled beforehand, e.g. with *r.fillnulls* or *r.resamp.bspline*, to avoid distortions.

**output**  
Output map, required: Hydrologically conditioned digital elevation model. By default, only minor modifications are done and not all sinks are removed.

**size**  
All sinks of up to **size** cells will be removed. Default is 4, if in doubt, decrease and not increase.

**mod**  
All sinks will be removed that require not more than **mod** cells to be modifed. Often, rather large sinks can be removed by carving through only few cells. Default is 4, if in doubt, increase and not decrease.

**-a**  
**Not recommended if input for *r.watershed* is generated.**  
With the **-a** flag set, all sinks will be removed using an impact reduction approach based on Lindsay & Creed (2005). The output will be a depression-less digital elevation model, suitable for e.g. *r.terraflow* or other hydrological analyses that require a depression-less DEM as input.

## <span id="notes">NOTES</span>

This module is designed for *r.watershed* with the purpose to slightly denoise a DEM prior to analysis. First, all one-cell peaks and pits are removed, then the actual hydrological corrections are applied. In most cases, the removal of one-cell extrema could already be sufficient to improve *r.watershed* results in difficult terrain, particularly nearly flat areas.

The impact reduction algorithm used by *r.hydrodem* is based on Lindsay & Creed (2005), with some additional checks for hydrological consistency. With complete sink removal, results of *r.terraflow* are very similar to results of *r.watershed*.

*r.hydrodem* uses the same method to determine drainage directions like *r.watershed*.

## <span id="references">REFERENCES</span>

Lindsay, J. B., and Creed, I. F. 2005. Removal of artifact depressions from digital elevation models: towards a minimum impact approach. Hydrological Processes 19, 3113-3126. DOI: [10.1002/hyp.5835](https://doi.org/10.1002/hyp.5835)

## <span id="see-also">SEE ALSO</span>

*[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.terraflow](https://grass.osgeo.org/grass-stable/manuals/r.terraflow.html), [r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html), [r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html), [r.resamp.bspline](https://grass.osgeo.org/grass-stable/manuals/r.resamp.bspline.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [r.hydrodem source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.hydrodem) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.hydrodem))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
