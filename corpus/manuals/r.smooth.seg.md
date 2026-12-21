<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.smooth.seg*** - Generates a piece-wise smooth approximation of the input raster and a discontinuity map.

## KEYWORDS

[raster](raster.html), [segmentation](topic_segmentation.html), [imagery](keywords.html#imagery), [edge detection](keywords.html#edge%20detection), [smoothing](keywords.html#smoothing)

## SYNOPSIS

<div id="name">

**r.smooth.seg**  

</div>

**r.smooth.seg --help**  

<div id="synopsis">

**r.smooth.seg** \[-**k**\] **in_g**=*name*\[,*name*,...\] **out_u**=*name* **out_z**=*name* \[**lambda**=*float*\] \[**alpha**=*float*\] \[**mxi**=*integer*\] \[**tol**=*float*\] \[**kepsilon**=*float*\] \[**beta**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Activate MSK model (Mumford-Shah with curvature term)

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

**in_g**=*name\[,*name*,...\]* **\[required\]**  
Input raster map to segment

**out_u**=*name* **\[required\]**  
Output segmented raster map

**out_z**=*name* **\[required\]**  
Output raster map with detected discontinuities

**lambda**=*float*  
Smoothness coefficient \[\>0\]

Default: *1.0*

**alpha**=*float*  
Discontinuity coefficient \[\>0\]

Default: *1.0*

**mxi**=*integer*  
Maximal number of numerical iterations

Default: *100*

**tol**=*float*  
Convergence tolerance \[\>0\]

Default: *0.001*

**kepsilon**=*float*  
Discontinuity thickness \[\>0\]

Default: *1.0*

**beta**=*float*  
Curvature coefficient \[\>=0\]

Default: *0.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.smooth.seg*** generates a piece-wise smooth approximation of the input raster map and a raster map of the discontinuities of the output approximation.  
The discontinuities of the output approximation are preserved from being smoothed. The values of the discontinuity map are close to one where the output approximation is "homogeneous", where the output approximation has discontinuities (edges) the values are close to zero.  
The module makes use of the *varseg* library which implements the Mumford-Shah \[1\] variational model for image segmentation. The Mumford-Shah variational model with curvature term \[2\] is also implemented in the library. The curvature term prevents the discontinuities from being shortened too much when the parameter alpha is set to very high values, (this happens very rarely).  
An overview of the underlying theory with some applications can be found in [\[3\]](https://doi.org/10.1016/j.isprsjprs.2012.02.005).  
Other examples of use of the module can be found [here](https://www.ing.unitn.it/~vittia/sw/sw_index.html) and in [this presentation \[FOSS4G 2009 - pdf\]](http://download.osgeo.org/osgeo/foss4g/2009/SPREP/2Thu/Parkside%20GO4/1500/Thu%20G04%201545%20Zatelli.pdf).  
For details on the numerical implementation see \[4\].

## <span id="notes">NOTES</span>

Remove any MASK before the execution of the module.  
  
Replace any NULL data (using *r.null*) with the map average value (calculate it with *r.univar*).  
  
The segmentation depends on the parameters alpha and lambda:

- alpha controls how many discontinuities are allowed to exist.
- lambda controls the smoothness of the solution.
- It is not possible to select the values of the parameters in an automatic way. Test some different values to understand their influence on the results.  
  Try the following procedure:
  - run the module with both alpha and lambda set to 1.0
  - run the module with alpha set to 1.0 and different values for lambda  
    e.g., 0.01, 0.1, 1, 10, 100
  - run the module with lambda set to 1.0 and different values for alpha  
    e.g., 0.01, 0.1, 1, 10, 100
  - see how the segmentations change and select the values that produce the result that best fits your requirements.

The module computes the segmentation by means of an iterative procedure.  
The module stops either when the number of iterations reaches the maximum number of iterations \[mxi\] or when the maximum difference between the solutions of two successive iterations is less than the convergence tolerance \[tol\].  
To stop the iteration procedure, it is easier to act on the maximum number of iterations parameter \[mxi\] than on the convergence tolerance parameter \[tol\].  
The number of iterations needed to reach the convergence tolerance increases for high values of the parameter lambda. The larger the total number of pixels of the input raster map the larger the number of iterations will be.  
  
The data type of the output raster maps is DOUBLE PRECISION.  
  
The module works on one raster map at a time, imagery groups are not supported.  
  
To avoid to inappropriately re-sampled the input raster map, the settings for the current region should be set so that:

- the resolution of the region matches the resolution of the input raster map;
- the boundaries of the region are lined up along the edges of the nearest cells in the input raster map.

The discontinuity thickness should be changed for test purposes only.  
  
The actual need to use the MSK model should be very rare, see \[4\]. Due to a different implementation of the MSK model with respect to MS one, the values of the parameters lambda and alpha in MSK have to be set independently from the values used in MS.

## <span id="example">EXAMPLE</span>

This example is based on the [North Carolina GRASS sample data set](https://grass.osgeo.org/download/sample-data):

<div>

``` code
# set the region to match the ortho_2001_t792_1m raster map:
g.region raster=ortho_2001_t792_1m -p

# select a smaller region:
g.region n=221725 s=220225 w=638350 e=639550 -p

# run r.smooth.seg:
r.smooth.seg in_g=ortho_2001_t792_1m out_u=u_OF out_z=z_OF lambda=10 alpha=200 mxi=250

# for a better visualization of the output raster map u_OF, set its color table to:
r.colors u_OF raster=ortho_2001_t792_1m

# compute the difference between the input raster map and the output raster map u_OF:
r.mapcalc "diff = abs(ortho_2001_t792_1m@PERMANENT - u_OF)"

# for a better visualization of the differences, compute the natural logarithm of the diff map:
r.mapcalc "log_diff = log(1 + diff)"

# and set its color table to the "differences" style:
r.colors log_diff color=differences

# for a better visualization of the output raster map u_OF, set its color table to:
r.colors z_OF color=bgyr

# run r.smooth.seg with different parameter values:
r.smooth.seg in_g=ortho_2001_t792_1m out_u=u1_OF out_z=z1_OF lambda=10 alpha=65 mxi=250
r.smooth.seg in_g=ortho_2001_t792_1m out_u=u2_OF out_z=z2_OF lambda=10 alpha=600 mxi=250
r.smooth.seg in_g=ortho_2001_t792_1m out_u=u3_OF out_z=z3_OF lambda=0.1 alpha=200 mxi=250
r.smooth.seg in_g=ortho_2001_t792_1m out_u=u4_OF out_z=z4_OF lambda=1 alpha=200 mxi=250

# visualize and compare the different results
```

</div>

## <span id="references">REFERENCES</span>

- **\[1\]** D. Mumford and J. Shah. *Optimal Approximation by Piecewise Smooth Functions and Associated Variational Problems*.  
  Communications on Pure Applied Mathematics, 42(5):577-685, 1989.  
  DOI: 10.1002/cpa.3160420503
- **\[2\]** R. March and M. Dozio. *A variational method for the recovery of smooth boundaries*.  
  Image and Vision Computing, 15(9):705-712, 1997.  
  DOI: 10.1016/S0262-8856(97)00002-4
- **\[3\]** A. Vitti. *The Mumford-Shah variational model for image segmentation: An overview of the theory, implementation and use*.  
  ISPRS Journal of Photogrammetry and Remote Sensing, 69:50-64, 2012.  
  DOI: 10.1016/j.isprsjprs.2012.02.005
- **\[4\]** A. Vitti. *Free discontinuity problems in image and signal segmentation*.  
  Ph.D. Thesis - University of Trento (Italy), 2008.  
  <https://documentation.ensg.eu/index.php?lvl=author_see&id=24344>

## <span id="see-also">SEE ALSO</span>

*[i.smap](https://grass.osgeo.org/grass-stable/manuals/i.smap.html), [i.zc](https://grass.osgeo.org/grass-stable/manuals/i.zc.html), [r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html), [r.mfilter](https://grass.osgeo.org/grass-stable/manuals/r.mfilter.html)*

## <span id="author">AUTHOR</span>

Alfonso Vitti  
  Dept. Civil, Environmental and Mechanical Engineering  
  University of Trento - Italy  
  alfonso.vitti \[at\] unitn.it

## SOURCE CODE

Available at: [r.smooth.seg source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.smooth.seg) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.smooth.seg))

Latest change: Wednesday Jul 01 11:49:28 2026 in commit: 7caa290cf2572948dbcab33564ccf9a6844a8466

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
