<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.gsflow.hruparams*** - Set parameters for GSFLOW Hydrologic Response Units (HRUs)

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**v.gsflow.hruparams**  

</div>

**v.gsflow.hruparams --help**  

<div id="synopsis">

**v.gsflow.hruparams** **elevation**=*name* \[**cov_type**=*name*\] \[**soil_type**=*name*\] **input**=*name* **output**=*name* **slope**=*string* **aspect**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**elevation**=*name* **\[required\]**  
Elevation raster

Name of input raster map

**cov_type**=*name*  
land cover: rast or int: 0=bare soil; 1=grass; 2=shrub; 3=tree; 4=conif

Name of input raster map

Default: *0*

**soil_type**=*name*  
soil: rast or int: 1=sand; 2=loam; 3=clay

Name of input raster map

Default: *2*

**input**=*name* **\[required\]**  
Sub-basins to become HRUs

Or data source for direct OGR access

**output**=*name* **\[required\]**  
HRUs

Name for output vector map

**slope**=*string* **\[required\]**  
Slope \[unitless\]: r.slope.aspect format=percent zscale=0.01

**aspect**=*string* **\[required\]**  
Aspect from r.slope.aspect

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.gsflow.hruparameters* uploads required parameters to run the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW to each of the hydrologic response units (HRU) in the study watershed.

## <span id="references">REFERENCES</span>

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## <span id="see-also">SEE ALSO</span>

[v.gsflow.export](v.gsflow.export.html), [v.gsflow.gravres](v.gsflow.gravres.html), [v.gsflow.grid](v.gsflow.grid.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.gsflow.hruparams source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.gsflow.hruparams) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.gsflow.hruparams))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
