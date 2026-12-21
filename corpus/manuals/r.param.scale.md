<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.param.scale*** - Extracts terrain parameters from a DEM.  
Uses a multi-scale approach by taking fitting quadratic parameters to any size window (via least squares).

## KEYWORDS

[raster](raster.html), [geomorphology](topic_geomorphology.html), [terrain](keywords.html#terrain), [elevation](keywords.html#elevation), [landform](keywords.html#landform), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.param.scale**  

</div>

**r.param.scale --help**  

<div id="synopsis">

**r.param.scale** \[-**c**\] **input**=*name* **output**=*name* \[**slope_tolerance**=*float*\] \[**curvature_tolerance**=*float*\] \[**size**=*integer*\] \[**method**=*string*\] \[**exponent**=*float*\] \[**zscale**=*float*\] \[**nprocs**=*integer*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Constrain model through central window cell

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

**output**=*name* **\[required\]**  
Name for output raster map containing morphometric parameter

**slope_tolerance**=*float*  
Slope tolerance that defines a 'flat' surface (degrees)

Default: *1.0*

**curvature_tolerance**=*float*  
Curvature tolerance that defines 'planar' surface

Default: *0.0001*

**size**=*integer*  
Size of processing window (odd number only)

Options: *3-499*

Default: *3*

**method**=*string*  
Morphometric parameter in 'size' window to calculate

Options: *elev, slope, aspect, profc, planc, longc, crosc, minic, maxic, feature*

Default: *elev*

**exponent**=*float*  
Exponent for distance weighting (0.0-4.0)

Default: *0.0*

**zscale**=*float*  
Vertical scaling factor

Default: *1.0*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.param.scale* extracts terrain parameters from a digital elevation model. Uses a multi-scale approach by fitting a bivariate quadratic polynomial to a given window size using least squares.

The module calculates the following parameters (terminology is from Wood, 1996 with related terminology used in other GRASS modules listed in brackets):

- *elev*: Generalised elevation value (for resampling purposes at different scale)
- *slope*: Magnitude of maximum gradient (steepest slope angle)
- *aspect*: Direction of maximum gradient (steepest slope direction=flow direction)
- *profc*: profile curvature (curvature intersecting with the plane defined by *Z* axis and maximum gradient direction). Positive values describe convex profile curvature, negative values concave profile curvature.
- *planc*: plan curvature (horizontal curvature, intersecting with the *XY* plane)
- *longc*: longitudinal curvature (profile curvature intersecting with the plane defined by the surface normal and maximum gradient direction)
- *crosc*: cross-sectional curvature (tangential curvature intersecting with the plane defined by the surface normal and a tangent to the contour - perpendicular to maximum gradient direction)
- *maxic*: maximum curvature (can be in any direction)
- *minic*: minimum curvature (in direction perpendicular to the direction of of maximum curvature)
- *feature*: Morphometric features: peaks, ridges, passes, channels, pits and planes

## <span id="notes">NOTES</span>

In *r.param.scale* the direction of maximum gradient (considered downslope) is stored as (West is 0 degree, East is +/- 180 degree):

- 0..+180 degree from West to North to East
- 0..-180 degree from West to South to East

Note that the aspect map is calculated differently from *[r.slope.aspect](r.slope.aspect.html)*.

## <span id="example">EXAMPLE</span>

The next commands will create a geomorphological map of the Spearfish sample dataset region:

<div class="code">

    g.region raster=elevation.10m -p
    r.param.scale in=elevation.10m output=morphology method=feature size=9

</div>

<div align="center" style="margin: 10px">

[<img src="r_param_scale_morph.jpg" data-border="0" width="600" alt="r.param.scale example" />  
](r_param_scale_morph.jpg) *Figure: Geomorphological map of a subregion in the Spearfish (SD) area*

</div>

## <span id="todo">TODO</span>

Fix bug when \`constrain through central cell' option selected. Create color tables for all output files (presently only on features).

## <span id="references">REFERENCES</span>

- Wood, J. (1996): The Geomorphological characterisation of Digital Elevation Models. Diss., Department of Geography, University of Leicester, U.K  
  online at: <http://hdl.handle.net/2381/34503>
- Java Code in [LandSerf](http://www.geog.le.ac.uk/jwo/research/LandSerf) that implements the same procedure

## <span id="see-also">SEE ALSO</span>

*[r.geomorphon](r.geomorphon.html), [r.slope.aspect](r.slope.aspect.html)*

## <span id="authors">AUTHORS</span>

[Jo Wood](MAILTO:jwo@le.ac.uk) - [ASSIST's home](http://www.geog.le.ac.uk/assist/index.html)

Update to FP 3/2002: L. Potrich, M. Neteler, S. Menegon (ITC-irst)

## SOURCE CODE

Available at: [r.param.scale source code](https://github.com/OSGeo/grass/tree/main/raster/r.param.scale) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.param.scale))

Latest change: Saturday Sep 05 11:26:30 2026 in commit: 2713aa78a80b2f7c8e9c1188bdae5a9814a0d88f

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
