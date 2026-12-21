<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.gsflow.reaches*** - Build stream "reaches" that link PRMS segments to MODFLOW cells

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**v.gsflow.reaches**  

</div>

**v.gsflow.reaches --help**  

<div id="synopsis">

**v.gsflow.reaches** **segment_input**=*name* **grid_input**=*name* **elevation**=*name* **output**=*name* \[**s_min**=*float*\] \[**h_stream**=*float*\] \[**upstream_easting_column_seg**=*string*\] \[**upstream_northing_column_seg**=*string*\] \[**downstream_easting_column_seg**=*string*\] \[**downstream_northing_column_seg**=*string*\] \[**tostream_cat_column_seg**=*string*\] \[**strthick**=*float*\] \[**strhc1**=*float*\] \[**thts**=*float*\] \[**thti**=*float*\] \[**eps**=*float*\] \[**uhc**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**segment_input**=*name* **\[required\]**  
PRMS stream segments

Or data source for direct OGR access

**grid_input**=*name* **\[required\]**  
MODFLOW grid

Or data source for direct OGR access

**elevation**=*name* **\[required\]**  
DEM for slope along reaches

Name of input raster map

**output**=*name* **\[required\]**  
Reaches for GSFLOW

Name for output vector map

**s_min**=*float*  
Minimum reach slope

Default: *0.0001*

**h_stream**=*float*  
Stream channel depth (bank height) \[m\]

Default: *1*

**upstream_easting_column_seg**=*string*  
Upstream easting (or x or lon) column name

Default: *x1*

**upstream_northing_column_seg**=*string*  
Upstream northing (or y or lat) column name

Default: *y1*

**downstream_easting_column_seg**=*string*  
Downstream easting (or x or lon) column name

Default: *x2*

**downstream_northing_column_seg**=*string*  
Downstream northing (or y or lat) column name

Default: *y2*

**tostream_cat_column_seg**=*string*  
Adjacent downstream segment cat (0 = offmap)

Default: *tostream*

**strthick**=*float*  
Streambed sediment thickness \[m\]

Default: *1*

**strhc1**=*float*  
Streambed hydraulic conductivity \[m/day\]

Default: *5*

**thts**=*float*  
theta_sat: Streambed saturated water content (i.e. porosity) \[unitless\]

Default: *0.35*

**thti**=*float*  
Streambed initial water content \[unitless\]

Default: *0.3*

**eps**=*float*  
Epsilon: streambed Brooks-Corey exponent \[unitless\]

Default: *3.5*

**uhc**=*float*  
Streambed unsaturated zone saturated hydraulic conductivity \[m/day\]

Default: *0.3*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.gsflow.reaches* produces channel "reaches", which are the intersection between PRMS stream segments and MODFLOW grid cells, for the USGS combined groundwater and surface-water model GSFLOW.

## <span id="references">REFERENCES</span>

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## <span id="see-also">SEE ALSO</span>

[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams), [v.gsflow.segments](v.gsflow.segments), [v.gsflow.mapdata](v.gsflow.mapdata), [v.stream.inbasin](v.stream.inbasin), [v.stream.network](v.stream.network)

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.gsflow.reaches source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.gsflow.reaches) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.gsflow.reaches))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
