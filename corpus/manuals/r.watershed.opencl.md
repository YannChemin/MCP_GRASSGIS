<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.watershed.opencl*** - GPU-accelerated (OpenCL) watershed analysis for basin-scale DEMs, a drop-in replacement for r.watershed.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [watershed](keywords.html#watershed), [OpenCL](keywords.html#OpenCL)

## SYNOPSIS

<div id="name">

**r.watershed.opencl**  

</div>

**r.watershed.opencl --help**  

<div id="synopsis">

**r.watershed.opencl** **elevation**=*name* **threshold**=*integer* \[**drainage**=*name*\] \[**accumulation**=*name*\] \[**stream**=*name*\] \[**basin**=*name*\] \[**device**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input elevation raster map

**threshold**=*integer* **\[required\]**  
Minimum size of exterior watershed basin (in cells)

**drainage**=*name*  
Name for output drainage direction map

**accumulation**=*name*  
Name for output flow accumulation map

**stream**=*name*  
Name for output stream segments map

**basin**=*name*  
Name for output unique basins map

**device**=*string*  
Compute backend to use

Options: *auto, gpu, cpu, omp*

Default: *auto*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.watershed.opencl* is a GPU-accelerated (OpenCL) watershed analysis module, intended as a drop-in replacement for *r.watershed* on basin-scale DEMs where the upstream module's single-threaded A\*-based flow-accumulation algorithm becomes impractically slow.

This module is under development. It currently implements the CLI contract only; no computation is performed yet.

## <span id="notes">NOTES</span>

Unlike *r.watershed*, drainage direction, flow accumulation, and stream/basin extraction are computed via OpenCL kernels selectable through the **device** option (`auto`, `gpu`, `cpu`, `omp`). See the project's `README_for_LLM.md` and `PLAN.md` for the algorithm decomposition and staged implementation plan.

## <span id="see-also">SEE ALSO</span>

*[r.watershed](r.watershed.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [r.watershed.opencl source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.watershed.opencl) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.watershed.opencl))

Latest change: Sunday Aug 23 09:55:38 2026 in commit: ae89e0c1f294745cfd343e48d027116998adcee2

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
