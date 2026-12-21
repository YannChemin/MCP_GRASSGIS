<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.stream.inbasin*** - Subset a stream network into just one of its basins

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [basins](keywords.html#basins), [hydrology](keywords.html#hydrology), [geomorphology](keywords.html#geomorphology)

## SYNOPSIS

<div id="name">

**v.stream.inbasin**  

</div>

**v.stream.inbasin --help**  

<div id="synopsis">

**v.stream.inbasin** \[-**s**\] **input_streams**=*name* \[**input_basins**=*name*\] \[**draindir**=*name*\] \[**cat**=*string*\] \[**coordinates**=*east,north*\] \[**output_basin**=*name*\] \[**output_streams**=*name*\] \[**output_pour_point**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Snap provided coordinates to nearest segment endpoint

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

**input_streams**=*name* **\[required\]**  
Stream network

Or data source for direct OGR access

**input_basins**=*name*  
Subbasins built alongside stream network

Or data source for direct OGR access

**draindir**=*name*  
Drainage directions (needed if exact coordinates used)

Name of input raster map

**cat**=*string*  
Farthest downstream segment category

**coordinates**=*east,north*  
Pour point coordinates

The alogorithm will find the closest stream segment

**output_basin**=*name*  
Vector output drainage basin

Name for output vector map

**output_streams**=*name*  
Streams within vector output drainage basin

Name for output vector map

**output_pour_point**=*name*  
Basin outlet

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

*v.stream.inbasin* uses the output of *v.stream.network* to select only those streams (and sub-basins) that are upstream of (and inclusive of) a selected link in the network. It is used as a step to develop GSFLOW model inputs for a watershed, but need not be exclusively used for that purpose. *v.stream.inbasin* expects the stream network attributes created by *v.stream.network* and named using the names *v.stream.network* uses by default. In other words, *v.stream.inbasin* will work on the output *v.stream.network* with default attribute names.

## <span id="references">REFERENCES</span>

- Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.
- Ng, G-H. Crystal, Andrew D. Wickert, Lauren D. Somers, Leila Saberi, Collin Cronkite-Ratcliff, Richard G. Niswonger, and Jeffrey M. McKenzie. "GSFLOW–GRASS v1. 0.0: GIS-enabled hydrologic modeling of coupled groundwater–surface-water systems." *Geoscientific Model Development* 11 (2018): 4755-4777. [DOI 10.5194/gmd-11-4755-2018](https://doi.org/10.5194/gmd-11-4755-2018)

## <span id="see-also">SEE ALSO</span>

*[v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.segments](v.gsflow.segments.html), [v.stream.network](v.stream.network.html)*

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.stream.inbasin source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.stream.inbasin) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.stream.inbasin))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
