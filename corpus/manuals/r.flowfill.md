<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.flowfill*** - Moves water downhill into pools or the ocean/map edge

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html)

## SYNOPSIS

<div id="name">

**r.flowfill**  

</div>

**r.flowfill --help**  

<div id="synopsis">

**r.flowfill** **input**=*name* **np**=*integer* \[**threshold**=*float*\] \[**h_runoff**=*float*\] \[**h_runoff_raster**=*name*\] \[**ties**=*string*\] \[**ffpath**=*string*\] \[**output**=*name*\] \[**water**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Input DEM

Name of input raster map

**np**=*integer* **\[required\]**  
Number of processors to use (\>= 3)

**threshold**=*float*  
Threshold water-surface elevation change to conclude calculation

Default: *0.001*

**h_runoff**=*float*  
Initial depth of uniform runoff \[thickness in map units\]

**h_runoff_raster**=*name*  
Initial depth of non-uniform runoff \[thickness in map units\]

Name of input raster map

**ties**=*string*  
Tie-handling: counterclockwise from Northwest (PREF) or random (RAND)

Options: *PREF, RAND*

Default: *PREF*

**ffpath**=*string*  
Path to the FlowFill executable

Default: *flowfill*

**output**=*name*  
Output DEM + pooled/remaining runoff

Name for output raster map

**water**=*name*  
Output water depth at the end of the run

Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.flowfill* runs the FlowFill code (Callaghan and Wickert, 2019) that moves water cell-by-cell to flood depressions in a DEM. It can be used as a simplified/cellular simulation of downslope flow (though not equivalent to physics-based approaches for flow) or as a tool to fill depressions in a DEM. For further information, see the README at <https://github.com/KCallaghan/FlowFill>.

## <span id="references">REFERENCES</span>

Callaghan, K.~L., and A.~D. Wickert (in revision), Computing water flow through complex landscapes, part 1: Incorporating depressions in flow routing using FlowFill, *Earth Surface Dynamics Discussions*, doi:10.5194/esurf-2019-11.

## <span id="see-also">SEE ALSO</span>

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html)  

## <span id="authors">AUTHORS</span>

Kerry L. Callaghan, Andrew D. Wickert

## SOURCE CODE

Available at: [r.flowfill source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.flowfill) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.flowfill))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
