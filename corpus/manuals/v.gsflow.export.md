<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.gsflow.export*** - Export databse tables and pour point for GSFLOW input and control files

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**v.gsflow.export**  

</div>

**v.gsflow.export --help**  

<div id="synopsis">

**v.gsflow.export** \[**reaches_input**=*name*\] \[**segments_input**=*name*\] \[**gravres_input**=*name*\] \[**hru_input**=*name*\] \[**pour_point_input**=*name*\] \[**bc_cell_input**=*name*\] \[**reaches_output**=*name*\] \[**segments_output**=*name*\] \[**gravres_output**=*name*\] \[**hru_output**=*name*\] \[**pour_point_boundary_output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**reaches_input**=*name*  
Reaches where stream segments overlap MODFLOW grid cells

Or data source for direct OGR access

**segments_input**=*name*  
Stream segments, coincident with HRUs

Or data source for direct OGR access

**gravres_input**=*name*  
Union of MODFLOW grid and HRUs

Or data source for direct OGR access

**hru_input**=*name*  
PRMS-style hydrologic response units

Or data source for direct OGR access

**pour_point_input**=*name*  
Pour point at the outlet of the basin

Or data source for direct OGR access

**bc_cell_input**=*name*  
Boundary condition cell downstream of pour point

Or data source for direct OGR access

**reaches_output**=*name*  
Reaches table, no file ext

Name for output vector map

**segments_output**=*name*  
Segments table, no file ext

Name for output vector map

**gravres_output**=*name*  
Gravity Reservoir output table for GSFLOW input, no file ext

Name for output vector map

**hru_output**=*name*  
HRU table, no file ext

Name for output vector map

**pour_point_boundary_output**=*name*  
Pour point and b.c. coordinates for GSFLOW input, no file ext

Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.gsflow.export* produces output tables and maps that are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW. These are read in through a sequence of ["GSFLOW pre-processor" scripts available at the University of Minnesota's Hydro GitHub page](https://github.com/UMN-Hydro/GSFLOW_pre-processor).

## <span id="notes">NOTES</span>

These outputs comprise many ASCII files that are read in by GSFLOW.

## <span id="references">REFERENCES</span>

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## <span id="see-also">SEE ALSO</span>

*[v.gsflow.gravres](v.gsflow.gravres.html), [v.gsflow.grid](v.gsflow.grid.html), [v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)*

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.gsflow.export source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.gsflow.export) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.gsflow.export))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
