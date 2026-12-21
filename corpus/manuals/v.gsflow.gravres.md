<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.gsflow.gravres*** - Set parameters for GSFLOW Hydrologic Response Units (HRUs)

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**v.gsflow.gravres**  

</div>

**v.gsflow.gravres --help**  

<div id="synopsis">

**v.gsflow.gravres** **hru_input**=*name* **grid_input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**hru_input**=*name* **\[required\]**  
Sub-basins

Or data source for direct OGR access

**grid_input**=*name* **\[required\]**  
MODFLOW grid

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Gravity reservoirs: union (AND) of sub-basins and MODFLOW grid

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

*v.gsflow.gravres* produces "gravity reservoirs" that are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW. Each "gravity reservoir" is the union between a hydrologic response unit (HRU) and part or all of a co-located MODFLOW grid cell. These link surface-water and groundwater flow.

## <span id="references">REFERENCES</span>

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## <span id="see-also">SEE ALSO</span>

*[v.gsflow.export](v.gsflow.export), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.reaches](v.gsflow.reaches), [v.gsflow.segments](v.gsflow.segments), [v.gsflow.mapdata](v.gsflow.mapdata), [v.stream.inbasin](v.stream.inbasin), [v.stream.network](v.stream.network)*

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.gsflow.gravres source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.gsflow.gravres) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.gsflow.gravres))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
