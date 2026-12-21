<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.vector.ruggedness*** - Vector Ruggedness Measure

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [terrain](keywords.html#terrain), [ruggedness](keywords.html#ruggedness), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.vector.ruggedness**  

</div>

**r.vector.ruggedness --help**  

<div id="synopsis">

**r.vector.ruggedness** **elevation**=*name*\[,*name*,...\] \[**size**=*integer*\[,*integer*,...\]\] **output**=*name*\[,*name*,...\] \[**slope**=*name*\] \[**aspect**=*name*\] \[**exponent**=*float*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**elevation**=*name\[,*name*,...\]* **\[required\]**  
DEM Raster Input

GRASS raster elevation map

**size**=*integer\[,*integer*,...\]*  
Size of neighbourhood

Size of neighbourhood to calculate the vector dispersion over. Multiple sizes are accepted to more efficiently calculate the VRM over different scales.

Default: *3*

**output**=*name\[,*name*,...\]* **\[required\]**  
Vector Ruggedness Measure Output

Name for output raster map(s)

**slope**=*name*  
Optional slope raster map

Optional slope raster map. If not supplied, then a slope map will be calculated internally.

**aspect**=*name*  
Optional aspect raster map

Optional aspect raster map. If not supplied, then an aspect map will be calculated internally.

**exponent**=*float*  
Exponent for distance weighting (zero is equal weights)

Default: *0*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#multi-scale-calculation" class="toc">MULTI-SCALE CALCULATION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.vector.ruggedness* represents a measurement of terrain ruggedness based on the methodology conceived by Sappington et al. (2007). The measure is calculated by decomposing slope and aspect into 3-dimensional vectors, and calculating the resultant vector magnitude within a user-specified moving window size using *r.neighbors*. The user can specify neighborhood size to measure ruggedness across larger scales. Neighborhood operations are performed using a rectangular window shape.

## <span id="multi-scale-calculation">MULTI-SCALE CALCULATION</span>

The *r.vector.ruggedness* tool provides an efficient approach of calculating the Vector Ruggedness Measure over multiple window sizes. The *size* argument accepts multiple answers (as a comma separated list), which will cause the tool to reuse the same slope, aspect and vector calculations, and apply them to the neighborhood operations that calculate the vector magnitudes. By default, both the calculation of the vectors and the vector magnitudes, including over different window sizes is performed in parallel using all available cores. To restrict parallel processing, the *nprocs* argument can be changed to use a smaller number of processing cores. When multiple sizes are used, the *output* raster name is appended with the window size. Optionally, pre-calculated slope and aspect maps (in degrees) can be used in the *slope* and *aspect* arguments to save computational time if the maps are already available.

## <span id="notes">NOTES</span>

This script was adapted from the original Sappington et al. (2007) script.

## <span id="example">EXAMPLE</span>

The examples are to be executed using the GRASS GIS sample North Carolina data set. To calculate the Vector Ruggedness Measure using a single neighborhood size:

<div class="code">

        r.vector.ruggedness elevation=elevation size=3 output=vrm

</div>

For efficient calculations of the Vector Ruggedness Measure over multiple neighborhood sizes, the slope, aspect and their x, y, z vectors will be reused during the calculation. The output name will be appended with the neighborhood size in order to identify the output maps:

<div class="code">

        r.vector.ruggedness elevation=elevation size=3,5,7,9,11 output=vrm

</div>

## <span id="references">REFERENCES</span>

Sappington, J.M., K.M. Longshore, and D.B. Thomson. 2007. Quantifying Landscape Ruggedness for Animal Habitat Analysis: A case Study Using Bighorn Sheep in the Mojave Desert. Journal of Wildlife Management. 71(5): 1419 -1426.

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)*

## <span id="author">AUTHOR</span>

Steven Pawley

## SOURCE CODE

Available at: [r.vector.ruggedness source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.vector.ruggedness) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.vector.ruggedness))

Latest change: Thursday Sep 17 18:50:29 2026 in commit: 13b0d7e3434345796ba5e1613558712328d7aa37

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
