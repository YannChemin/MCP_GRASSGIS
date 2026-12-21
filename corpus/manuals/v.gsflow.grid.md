<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.gsflow.grid*** - Builds grid for the MODFLOW component of GSFLOW

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**v.gsflow.grid**  

</div>

**v.gsflow.grid --help**  

<div id="synopsis">

**v.gsflow.grid** **basin**=*name* **pour_point**=*name* \[**raster_input**=*name*\] **dx**=*string* **dy**=*string* **output**=*name* \[**mask_output**=*name*\] **bc_cell**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**basin**=*name* **\[required\]**  
Study basin, over which to build a MODFLOW grid

Or data source for direct OGR access

**pour_point**=*name* **\[required\]**  
Pour point, to which row and col (MODFLOW) will be added

Or data source for direct OGR access

**raster_input**=*name*  
Raster to be resampled to grid resolution

Name of input raster map

**dx**=*string* **\[required\]**  
Cell size suggestion (x / E / zonal), map units: rounds to DEM

**dy**=*string* **\[required\]**  
Cell size suggestion (y / N / meridional), map units: rounds to DEM

**output**=*name* **\[required\]**  
MODFLOW grid

Name for output vector map

**mask_output**=*name*  
Raster basin mask: inside (1) or outside (0) the watershed?

Name for output raster map

**bc_cell**=*name* **\[required\]**  
Constant-head boundary condition cell

Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.gsflow.grid* generates the MODFLOW grid and associated basin mask that are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW.

## <span id="references">REFERENCES</span>

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## <span id="see-also">SEE ALSO</span>

[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [r.gsflow.hydrodem](r.gsflow.hydrodem.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.gsflow.grid source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.gsflow.grid) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.gsflow.grid))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
