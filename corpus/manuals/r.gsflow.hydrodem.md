<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.gsflow.hydrodem*** - Creates hydrologically correct MODFLOW DEM from higher-res DEM

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**r.gsflow.hydrodem**  

</div>

**r.gsflow.hydrodem --help**  

<div id="synopsis">

**r.gsflow.hydrodem** **dem**=*name* **grid**=*name* **streams**=*name* **streams_modflow**=*name* \[**dem_modflow**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**dem**=*name* **\[required\]**  
Input higher-resolution elevation data

Name of input raster map

**grid**=*name* **\[required\]**  
MODFLOW grid

Or data source for direct OGR access

**streams**=*name* **\[required\]**  
Vector map of stream network (lines)

Or data source for direct OGR access

**streams_modflow**=*name* **\[required\]**  
Stream network at MODFLOW grid resolution

Name for output raster map

**dem_modflow**=*name*  
Hydrologically corrected DEM at MODFLOW grid resolution

Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.gsflow.hydrodem* generates a hydrologically-correct MODFLOW DEM for GSFLOW based on higher-resolution flow routing. It does so by taking minimum grid cell elevations where streams are present, and mean grid cell elevations elsewhere, while coarsening the resolution to that of the specified MODFLOW grid resolution.

## <span id="references">REFERENCES</span>

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## <span id="see-also">SEE ALSO</span>

[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.reaches](v.gsflow.reaches), [v.gsflow.segments](v.gsflow.segments), [v.gsflow.mapdata](v.gsflow.mapdata), [v.stream.inbasin](v.stream.inbasin), [v.stream.network](v.stream.network)

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [r.gsflow.hydrodem source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.gsflow.hydrodem) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.gsflow.hydrodem))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
