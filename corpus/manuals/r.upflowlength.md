<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.upflowlength*** - Calculates upstream flow length from a flow direction raster map using the Memory-Efficient Upstream Flow Length (MEUFL) OpenMP parallel algorithm by Cho (2026).

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [upstream flow length](keywords.html#upstream%20flow%20length)

## SYNOPSIS

<div id="name">

**r.upflowlength**  

</div>

**r.upflowlength --help**  

<div id="synopsis">

**r.upflowlength** **input**=*name* **format**=*string* \[**encoding**=*string*\] **output**=*name* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input flow direction raster map

**format**=*string* **\[required\]**  
Format of input flow direction raster map

Options: *auto, degree, 45degree, power2, taudem, custom*

Default: *auto*

**auto**: auto-detect direction format except taudem

**degree**: degrees CCW from East

**45degree**: degrees CCW from East divided by 45 (e.g. r.watershed)

**power2**: powers of 2 CW from East (e.g., r.terraflow, ArcGIS)

**taudem**: 1-8 for E-SE CCW, not auto-detected (e.g., TauDEM D8FlowDir)

**custom**: use encoding

**encoding**=*string*  
Flow direction encoding for custom format

Eight integers for E,SE,S,SW,W,NW,N,NE

**output**=*name* **\[required\]**  
Name for output longest flow paths vector map

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.upflowlength* calculates upstream flow length using the [Memory-Efficient Upstream Flow Length (MEUFL)](https://github.com/HuidaeCho/meufl) OpenMP parallel algorithm by Cho (2026).

## <span id="notes">NOTES</span>

*r.upflowlength* can automatically recognize the following three different formats of flow directions: **degree**, **45degree**, and **power2**. The **degree** format starts just above 0° at East (excluding 0° itself) and goes counterclockwise up to 360°, which also corresponds to East. The **45degree** format divides the degree format by 45°. The **power2** format starts from 1 at East and doubles clockwise up to Northeast.

<div align="center">

![Auto-detected flow direction formats](r_upflowlength_formats.png)

</div>

*r.upflowlength* also supports the **taudem** format, which is used by [TauDEM](https://github.com/dtarb/TauDEM)'s D8FlowDir. This format is not auto-detected because it shares the same encoding range of the **45degree** format. Additionally, the module can accept any integer encodings with the **custom** format and **encoding** option, which uses eight numbers for E, SE, S, SW, W, NW, N, and NE. For example, to encode the **45degree** format using this method, one can use **format=custom encoding=8,7,6,5,4,3,2,1**.

<div align="center">

![Custom flow direction formats](r_upflowlength_custom_formats.png)

</div>

When parallel processing is enabled with the **nprocs** option, *r.upflowlength* uses OpenMP's shared-memory model and the specified number of threads to parallelize the computation.

## <span id="examples">EXAMPLES</span>

These examples use the North Carolina sample dataset.

Extract all draining cells (all outlets for the elevation raster), and calculate all watersheds and longest flow paths:

<div class="code">

    # set computational region
    g.region -ap rast=elevation

    # calculate drainage directions using r.watershed
    r.watershed -s elev=elevation drain=drain

    # calculate upstream flow length
    r.upflowlength input=drain output=uflen

    # or using a custom format for r.watershed drainage (8-1 for E-NE CW)
    r.upflowlength input=drain format=custom encoding=8,7,6,5,4,3,2,1 output=uflen2

</div>

<div align="center">

![](r_upflowlength_elevation_example.png)

</div>

Perform the same analysis using the statewide DEM, elev_state_500m:

<div class="code">

    # set computational region
    g.region -ap rast=elev_state_500m

    # calculate drainage directions using r.watershed
    r.watershed -s elev=elev_state_500m drain=nc_drain

    # calculate upstream flow length
    r.upflowlength input=nc_drain output=nc_uflen

    # or using a custom format for r.watershed drainage (8-1 for E-NE CW)
    r.upflowlength input=nc_drain format=custom encoding=8,7,6,5,4,3,2,1 output=nc_uflen2

</div>

<div align="center">

![](r_upflowlength_elev_state_500m_example.png)

</div>

## <span id="see-also">SEE ALSO</span>

*[r.hydrobasin](r.hydrobasin.html), [r.lfp](r.lfp.html), [r.flowaccumulation](r.flowaccumulation.html), [r.accumulate](r.accumulate.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## <span id="references">REFERENCES</span>

Huidae Cho, September 2026. *Flow in Float: Memory-Efficient Upstream Flow Length Parallel Computation Using an IEEE-754-Based Union Encoding.* Environmental Modelling & Software 204, 107045. [doi:10.1016/j.envsoft.2026.107045](https://doi.org/10.1016/j.envsoft.2026.107045).

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com) ([HydroCS](https://hydro.isnew.info/), New Mexico State University)

## SOURCE CODE

Available at: [r.upflowlength source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.upflowlength) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.upflowlength))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
