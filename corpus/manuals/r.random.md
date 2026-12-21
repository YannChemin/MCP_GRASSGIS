<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.random*** - Creates randomly placed raster cells or vector points  
Creates a raster map and vector point map containing randomly located cells and points.

## KEYWORDS

[raster](raster.html), [sampling](topic_sampling.html), [vector](keywords.html#vector), [random](keywords.html#random), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**r.random**  

</div>

**r.random --help**  

<div id="synopsis">

**r.random** \[-**snzb**\] **input**=*name* \[**cover**=*name*\] **npoints**=*number\[%\]* \[**raster**=*name*\] \[**vector**=*name*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Generate random seed (result is non-deterministic)

**-n**  
Generate points also for NULL cells

**-z**  
Generate vector points as 3D points

Input raster values will be used for Z coordinates

**-b**  
Do not build topology

Do not build topology for vector points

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
Name of input raster map

**cover**=*name*  
Name of cover raster map

**npoints**=*number\[%\]* **\[required\]**  
The number of points (or cells) to generate

The number of vector points or raster cells to generate, possibly as a percentage of number of cells

**raster**=*name*  
Name for output raster map

**vector**=*name*  
Name for output vector map

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#placement-of-cells-and-points" class="toc">Placement of cells and points</a>
  - <a href="#number-of-cells-and-points" class="toc">Number of cells and points</a>
  - <a href="#values" class="toc">Values</a>
  - <a href="#vector-output" class="toc">Vector output</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#random-2d-vector-elevation-points" class="toc">Random 2D vector elevation points</a>
  - <a href="#random-3d-vector-elevation-points" class="toc">Random 3D vector elevation points</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *r.random* creates a raster map with values in random places. Alternatively, it creates random vector points at these places. Number of random cells or points can be a fixed number or a percentage of cells from the input. By default, generated cells or points will be subset of non-NULL cells of the input. Resulting raster map consists of original cell values at the selected random locations and NULL (no data) values elsewhere.

### <span id="placement-of-cells-and-points">Placement of cells and points</span>

The module allows the user to create a raster map and/or a vector points map containing coordinates of points whose locations have been randomly determined. The module places these randomly generated vector points within the current computational region and raster mask (if any), on non-NULL raster cells in a user-specified raster map. If the user sets the **-n** flag, points will be randomly generated across all cells (even those with NULL values). Cells in the resulting raster overlap with the cells of the input raster based on the current computational region. Points in the resulting vector map are placed in cell centers of these cells.

### <span id="number-of-cells-and-points">Number of cells and points</span>

The user may specify the quantity of random locations to be generated either as a *positive integer* (e.g., 10), or as a *percentage of the raster map's cells* (e.g., 10%, or 3.05%). The number of cells considered for the percentage reflects whether or not the **-n** flag was given. Options are 0-100; fractions of percent may be stated as decimals (e.g., 66.67%, or 0.05%).

### <span id="values">Values</span>

The cell values and corresponding category names (if present) associated with the random point locations in the *input* map are assigned to the newly generated cells in the *raster* map. If the **-n** is specified, then a unique entry is made for the value used where the *input* was NULL. This value is at least 1 less than the smallest value in the *input* raster and is given a medium gray color.

If a *cover* raster map is specified, values are taken from the *cover* raster map instead of the *input* raster map. If a *cover* raster map is specified and the *cover* map contains NULL (no data) values, these points are suppressed in the resulting *vector* or *raster* map.

### <span id="vector-output">Vector output</span>

The *vector* file created by *r.random* contains vector points that represent the *center points* of the randomly generated cells. A *value* attribute contains the cell value of the *input* raster (or the assigned value when **-n** is used). If a *cover* map is additionally specified, a second column *covervalue* is populated with raster values from the *cover* map.

If the user sets the **-b** flag, vector points are written without topology to minimize the required resources. This is suitable input to *v.surf.rst* and other vector modules.

## <span id="notes">NOTES</span>

To decide on the number of points *r.random* will create, use *[r.univar](r.univar.html)*, *[g.region](g.region.html)*, or *[r.report](r.report.html)*. *r.univar* is the fastest way to obtain number of non-NULL cells and NULL cells in a raster map given the current computational region and raster mask:

<div class="code">

    r.univar map=inputmap

</div>

The text output contains total number of null and non-null cells (called `cells` in the machine-readable shell script style output), total null cells (`null_cells`), and number of non-null cells (`n`). Alternatively, you can use the following to examine the computational region and the raster map:

<div class="code">

    g.region -p
    r.report map=inputmap units=c null="*" nsteps=1

</div>

To create random vector point locations within some, but not all, categories of a integer input raster map (aka CELL raster map), the user must first create a reclassified raster map of the original raster map (e.g., using the GRASS module *[r.reclass](r.reclass.html)*) that contains only the desired categories, and then use the reclassed raster map as input to *r.random*.

## <span id="examples">EXAMPLES</span>

### <span id="random-2d-vector-elevation-points">Random 2D vector elevation points</span>

Random vector elevation points sampled from elevation map in the North Carolina sample dataset region, result stored in 2D vector map:

<div class="code">

    g.region raster=elevation -p
    r.random elevation vector=elevrand n=100
    v.db.select elevrand
    v.univar elevrand col=value type=point

</div>

### <span id="random-3d-vector-elevation-points">Random 3D vector elevation points</span>

Random vector elevation points sampled from elevation map in the North Carolina sample dataset region with collocated values sampled from landuse map, result stored in 3D vector map:

<div class="code">

    g.region raster=elevation -p
    r.random -z elevation cover=landclass96 vector=luserand3d n=100

    # data output (value: elevation, covervalue: landuse class):
    v.db.select luserand3d
    cat|value|covervalue
    1|111.229591|5
    2|71.093758|1
    3|122.51075|5
    4|146.17395|4
    ...

</div>

## <span id="see-also">SEE ALSO</span>

- *[g.region](g.region.html)* for setting the computational region and examining the total number of cells,
- *[r.reclass](r.reclass.html)* for working only with subset of values in the raster map,
- *[v.random](v.random.html)* for generating vector points without any involvement of raster data,
- *[r.random.cells](r.random.cells.html)* for generating random cells with with spatial dependence (minimal distance),
- *[r.surf.random](r.surf.random.html)* as an option for generating random cell values,
- *[v.surf.rst](v.surf.rst.html)* as an option for creating a surface from sampled points.

## <span id="authors">AUTHORS</span>

Dr. James Hinthorne, GIS Laboratory, Central Washington University

Modified for GRASS 5.0 by Eric G. Miller

Cover map support by Markus Neteler, 2007

## SOURCE CODE

Available at: [r.random source code](https://github.com/OSGeo/grass/tree/main/raster/r.random) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.random))

Latest change: Friday Sep 18 14:48:08 2026 in commit: 08f30e8994dcce1437d4d295cf9d7cdbf8ad9094

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
