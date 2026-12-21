<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.popgrowth*** - Set of population models (fisheries science)

## KEYWORDS

[Population growth model](Population_growth_model.html)

## SYNOPSIS

<div id="name">

**r.popgrowth**  

</div>

**r.popgrowth --help**  

<div id="synopsis">

**r.popgrowth** \[-**i**\] **n_initial**=*string* **timesteps**=*integer* \[**exponential_output**=*name*\] \[**r_exp_value**=*float*\] \[**r_exp_map**=*string*\] \[**ricker_output**=*name*\] \[**k_value**=*integer*\] \[**k_map**=*string*\] \[**r_rick_value**=*float*\] \[**r_rick_map**=*string*\] \[**population_patches**=*string*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Calculate models with rounded integer values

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

**n_initial**=*string* **\[required\]**  
Map of number of individuals per cell at time t0 (initial population size)

**timesteps**=*integer* **\[required\]**  
Number of time steps

Default: *1*

**exponential_output**=*name*  
Name for exponential model output map

**r_exp_value**=*float*  
Cell-specific fixed value of intrinsic rate of increase, log(finite rate of increase, lambda)

**r_exp_map**=*string*  
Map of cell-specific intrinsic rate of increase, log(finite rate of increase, lambda)

**ricker_output**=*name*  
Name for Ricker model output map

**k_value**=*integer*  
Fixed value of carrying capacity of the environment (per cell)

**k_map**=*string*  
Map of carrying capacity of the environment (per cell)

**r_rick_value**=*float*  
Cell-specific fixed value of intrinsic rate of increase (Ricker)

**r_rick_map**=*string*  
Map of cell-specific intrinsic rate of increase (Ricker)

**population_patches**=*string*  
Optional raster map of patches of single populations. If provided, growth models are calculated based on these patches (patch-averaged r and cumulated k).

**seed**=*integer*  
fixed seed for random rounding

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.popgrow* calculates classical models of population growths. The module creates a new raster map of population size (abundance) after a specified number of time steps based on an intial populations size (input raster).

Available models for populations growth: Exponential growth and the Ricker model.

## <span id="examples">EXAMPLES</span>

TBD.

## <span id="see-also">SEE ALSO</span>

## <span id="author">AUTHOR</span>

Johannes Radinger  
*Leibniz-Institute of Freshwater Ecology and Inland Fisheries (IGB)  
Berlin, Germany*

## SOURCE CODE

Available at: [r.popgrowth source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.popgrowth) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.popgrowth))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
