<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.flowaccumulation*** - Calculates flow accumulation from a flow direction raster map using the Memory-Efficient Flow Accumulation (MEFA) parallel algorithm by Cho (2023).

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [accumulation](keywords.html#accumulation)

## SYNOPSIS

<div id="name">

**r.flowaccumulation**  

</div>

**r.flowaccumulation --help**  

<div id="synopsis">

**r.flowaccumulation** \[-**omzZn**\] **direction**=*name* **format**=*string* \[**weight**=*name*\] **output**=*name* **type**=*string* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Check overflow and exit if it occurs

**-m**  
Use less memory

**-z**  
Initialize to zero and nullify it later

**-Z**  
Initialize to and leave zero instead of nullifying it

**-n**  
Treat null weight as zero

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

**direction**=*name* **\[required\]**  
Name of input direction raster map

**format**=*string* **\[required\]**  
Format of input direction raster map

Options: *auto, degree, 45degree, power2*

Default: *auto*

**auto**: auto-detect direction format

**degree**: degrees CCW from East

**45degree**: degrees CCW from East divided by 45 (e.g. r.watershed)

**power2**: powers of 2 CW from East (e.g., r.terraflow, ArcGIS)

**weight**=*name*  
Name of input weight raster map

**output**=*name* **\[required\]**  
Name for output flow accumulation raster map

**type**=*string* **\[required\]**  
Type of raster map to be created

Storage type for resultant raster map

Options: *CELL, FCELL, DCELL*

Default: *CELL*

**CELL**: Integer

**FCELL**: Single precision floating point

**DCELL**: Double precision floating point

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

*r.flowaccumulation* calculates flow accumulation from a flow direction raster map using the Memory-Efficient Flow Accumulation (MEFA) parallel algorithm by Cho (2023).

## <span id="notes">NOTES</span>

Unlike *r.watershed*, but just like *r.accumulate*, *r.flowaccumulation* does not require elevation data to calculate flow accumulation. Instead, this module only uses a flow direction raster map to trace and accumulate the amount of flow draining through and including each cell.

The module recognizes three different formats of flow directions:

<div align="center">

![degree](r_flowaccumulation_formats.png)

</div>

Because it does not use elevation data (e.g., slope), flow accumulation is calculated by single flow direction (SFD) routing and may not be comparable to the result from multiple flow direction (MFD) routing.

By default, the module allows cell values to overflow the maximum value of the specified output **type** to avoid excessive checks. With the **-o** flag, it prints a fatal error and exits if an overflow occurs.

The module uses extra memory to store an intermediate output matrix and it is generally faster than with the **-m** flag because intermediate results need not be calculated repeatedly. On heavy swapping, however, computation can be faster with the **-m** flag because of reduced memory allocation. With this flag, intermediate results are calculated as needed and never stored in memory.

Cells in the output matrix are initialized to null and need not be nullified after computation. With the **-z** flag, they are initialized to zero and those outside flow accumulation are nullified later. With this flag, it can be faster on heavy swapping because of less write operations for nullifying remaining zero cells outside flow accumulation, compared to null-initialization of the entire region without this flag. However, when there is not much swapping (e.g., data fit in the physical memory), the **-z** flag can be slower with additional zero-comparison operations. The **-Z** flag is similar to the **-z** flag, but zero cells are not nullified and are saved in the output map.

Weighted flow accumulation can be computed using the **weight** option. When this option is given, the data type for flow accumulation is automatically promoted to that of the weight map if the **type** option is not explicitly given, but one can choose to use a different data type if needed (e.g., FCELL for CELL weights, DCELL for FCELL weights). However, CELL cannot be used for FCELL or DCELL weighting to maintain floating-point precision. Similarly, FCELL cannot be used for DCELL weighting. The data type will be promoted in these cases, ignoring the user request. The **-o**, **-z**, and **-Z** flags cannot be used with the **weight** option.

## <span id="examples">EXAMPLES</span>

These examples use the North Carolina sample dataset.

Calculate flow accumulation using *r.watershed* and *r.flowaccumulation*:

<div class="code">

    # set computational region
    g.region -p raster=elevation

    # calculate positive flow accumulation and drainage directions using r.watershed
    # for comparison, use -s (SFD)
    r.watershed -sa elevation=elevation accumulation=flow_accum drainage=drain_directions

    # calculate flow accumulation using r.flowaccumulation
    r.flowaccumulation direction=drain_directions output=flow_accum_new

    # copy color table
    r.colors map=flow_accum_new raster=flow_accum

    # check difference between flow_accum and flow_accum_new
    r.mapcalc expression="flow_accum_diff=if(flow_accum-flow_accum_new, flow_accum-flow_accum_new, null())"

</div>

![](r_flowaccumulation_nc_example.png)

There are slight differences between the two output maps. The yellow and purple cells show the difference raster map (*flow_accum_diff*). The red arrows and numbers represent drainage directions (*drain_directions*) and flow accumulation by *r.watershed* (*flow_accum*), respectively. Note that some cells close to headwater cells are assigned 1 even though they are located downstream of other cells.

![](r_flowaccumulation_r_watershed_nc_example.png)

For comparison, these numbers show the new flow accumulation by *r.flowaccumulation* (*flow_accum_new*). The same cells are properly accumulated from the headwater cells.

![](r_flowaccumulation_nc_comparison.png)

## <span id="see-also">SEE ALSO</span>

*[r.accumulate](r.accumulate.html), [r.hydrobasin](r.hydrobasin.html), [r.upflowlength](r.upflowlength.html), [r.lfp](r.lfp.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html), [r.stream.distance](r.stream.distance.html)*

## <span id="references">REFERENCES</span>

Huidae Cho, September 2023. *Memory-Efficient Flow Accumulation Using a Look-Around Approach and Its OpenMP Parallelization.* Environmental Modelling & Software 167, 105771. [doi:10.1016/j.envsoft.2023.105771](https://doi.org/10.1016/j.envsoft.2023.105771).

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com) ([HydroCS](https://hydro.isnew.info/), New Mexico State University)

## SOURCE CODE

Available at: [r.flowaccumulation source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.flowaccumulation) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.flowaccumulation))

Latest change: Friday Jun 05 07:11:16 2026 in commit: da48f2981a5dab11a7b5c5ecd0e633925a04807a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
