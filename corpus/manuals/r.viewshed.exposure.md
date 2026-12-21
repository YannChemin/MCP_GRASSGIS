<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.viewshed.exposure*** - Visual exposure to defined exposure source.  
Computes visual exposure to defined exposure source using weighted parametrised cumulative viewshed analysis.

## KEYWORDS

[raster](raster.html), [viewshed](topic_viewshed.html), [line of sight](keywords.html#line%20of%20sight), [LOS](keywords.html#LOS), [visual exposure](keywords.html#visual%20exposure), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.viewshed.exposure**  

</div>

**r.viewshed.exposure --help**  

<div id="synopsis">

**r.viewshed.exposure** \[-**cr**\] **input**=*name* **output**=*name* \[**source**=*name*\] \[**sourcecat**=*value*\] \[**sampling_points**=*name*\] \[**weights**=*name*\] \[**observer_elevation**=*value*\] \[**range**=*value*\] \[**function**=*name*\] \[**b1_distance**=*value*\] \[**sample_density**=*value*\] \[**seed**=*value*\] \[**refraction_coeff**=*value*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Consider the curvature of the earth (current ellipsoid)

**-r**  
Consider the effect of atmospheric refraction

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
Name of input digital surface raster map

Name of input raster map

**output**=*name* **\[required\]**  
Name of output raster map of visual exposure

Name for output raster map

**source**=*name*  
Name of input raster map of exposure source

Name of input raster map

**sourcecat**=*value*  
Raster values to use as exposure source

1-

Default: *\**

**sampling_points**=*name*  
Name of input vector map of sampling points

Or data source for direct OGR access

**weights**=*name*  
Name of input raster map of viewshed weights

Name of input raster map

**observer_elevation**=*value*  
Observer elevation above the ground

0.0-

Options: *0.0-*

Default: *1.5*

**range**=*value*  
Exposure range

0.0- , -1 for infinity

Options: *0.0-*

Default: *100*

**function**=*name*  
Viewshed parametrisation function

Binary, Distance_decay, Fuzzy_viewshed, Visual_magnitude, Solid_angle

Options: *Binary, Distance_decay, Fuzzy_viewshed, Visual_magnitude, Solid_angle*

Default: *Distance_decay*

**b1_distance**=*value*  
Radius around the observer where clarity is perfect. Used in fuzzy viewshed function.

Default: *10*

**sample_density**=*value*  
Density of sampling points

0.0-100.0

Options: *0.0-100.0*

Default: *25*

**seed**=*value*  
Random seed, default \[random\]

0-

Options: *0-*

**refraction_coeff**=*value*  
Refraction coefficient

0.0-1.0

Options: *0.0-1.0*

Default: *0.14286*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#the-algorithm" class="toc">The algorithm</a>
  - <a href="#memory-and-parallel-processing" class="toc">Memory and parallel processing</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.viewshed.exposure* computes visual exposure to given exposure source(s) using weighted (optional) parametrised (optional) cumulative viewshed.

### <span id="the-algorithm">The algorithm</span>

The processing workflow of the module consists of five steps:

1.  Random sampling of exposure source raster map with vector points,
2.  Calculating binary viewshed for each exposure source point,
3.  Optional parametrisation of the binary viewshed,
4.  Optional weighting of the (parametrised) viewshed,
5.  Cumulating the (weighted) (parametrised) viewsheds.

<div align="center" style="margin: 10px">

[<img src="r_viewshed_exposure_workflow.png" data-border="0" width="489" height="545" alt="r.viewshed.exposure workflow" />](r_viewshed_exposure_workflow.png)  
*Processing workflow*

</div>

#### 1. Random sampling of exposure source raster map with vector points

To improve computational efficiency, the exposure source raster map is randomly sampled with defined density (0-100%; option **sample_density**). In general, lower sampling densities lead to lower accuracy, higher uncertainty of the result and lower processing time, while higher sampling densities lead to higher accuracy, lower uncertainty of the result and longer processing time. Alternatively, it is possible to replace the exposure source raster map with own vector map of exposure source points (option **sampling_points**).

#### 2. Binary viewshed for each exposure source point

A binary viewshed for each exposure source point is calculated using [r.viewshed](https://grass.osgeo.org/grass-stable/manuals/r.viewshed.html) module. The height of exposure source point above the surface is 0m. The height of observer point (exposure receiver) above the surface is specified by option **observer_elevation**. Viewshed radius (range of visual exposure) is specified by option **max_distance**.

#### 3. (optional) Parametrisation of the binary viewshed

The module supports different parametrization functions to better reflect human visual perspective by accounting for the variable contribution of the exposure source pixels to visual exposure depending on their distance, slope and aspect relative to the observer (option **function**). Four parametrisation functions are implemented: *distance decay function*, *fuzzy viewshed function*, *visual magnitude function* and *solid angle function*.

In *distance decay function*, the contribution of an exposure source pixel *xi* to visual exposure at the observer pixel decreases in proportion to the square of distance between the exposure source pixel and the observer: *D(xi) = A/v<sup>2</sup>*; *A* is the area of the exposure source pixel, *v* is the distance between the exposure source pixel and the observer. See Grêt-Regamey et al. (2007) and Chamberlain and Meitner (2013) for more details.

In *fuzzy viewshed function*, the contribution of an exposure source pixel *xi* to visual exposure at the observer pixel depends on the distance between the exposure source pixel and the observer and the radius of perfect clarity. See Fisher (1994) and Ogburn (2006) for more details.

In *visual magnitude function*, the contribution of an exposure source pixel *xi* to visual exposure at the observer pixel depends on the pixel's slope, aspect and distance relative to the observer. See Chamberlain and Meitner (2013) for more details.

In *solid angle function*, the contribution of an exposure source pixel *xi* to visual exposure at the observer pixel is calculated as a solid angle, i.e. the area (in sterradians) of the observer's eye retina covered by the exposure source pixel. See Domingo-Santos et al. (2011) for more details.

#### 4. (optional) Weighting of the (parametrised) viewshed

Weighting of the individual (parametrised) viewsheds enables modelling variable intensities of the exposure sources. The individual viewsheds are multiplied by values extracted from the weights raster map (option **weights**) at the exposure source points.

#### 5. Cumulating the (weighted) (parametrised) viewsheds

After each iteration, the partial viewsheds are cumulated (added), resulting in a raster of (weighted) (parametrised) cumulative viewshed. This raster represents visual exposure to the exposure source.

### <span id="memory-and-parallel-processing">Memory and parallel processing</span>

Options **memory** specifies the amount of memory allocated for viewshed computation. Option **nprocs** specifies the number of cores used in parallel processing. In parallel processing, the computation of individual viewsheds is randomly distributed across the specified cores.

## <span id="examples">EXAMPLES</span>

Computation of visual exposure to major roads in South-West Wake county, North Carolina. Input data are a terrain model and a raster map of major roads from NC dataset. Viewshed parametrisation function is set to none (example 1) and solid angle (example 2). Sampling density is set to 50%, exposure range to 2km.

<div class="code">

    # set computation region to terrain model
    g.region raster=elevation@PERMANENT

    # calculate visual exposure
    # no viewshed parametrisation function (binary viewshed)
    r.viewshed.exposure input=elevation@PERMANENT
      output=exposure_roadsmajor_b
      source=roadsmajor@PERMANENT
      observer_elevation=1.50
      max_distance=2000
      sample_density=50 memory=5000 nprocs=25

    # calculate visual exposure
    # solid anfle viewshed parametrisation function
    r.viewshed.exposure input=elevation@PERMANENT
      output=exposure_roadsmajor_s
      source=roadsmajor@PERMANENT
      observer_elevation=1.50
      max_distance=2000
      function=solid_angle
      sample_density=50 memory=5000 nprocs=25

    # scale solid angle values for visualisation purposes
    # (see Domingo-Santos et al., 2011)
    r.mapcalc expression=exposure_roadsmajor_s_rescaled =
      if(exposure_roadsmajor_s@user1>=0.2*3.1416,1,1/
      (-1* log(exposure_roadsmajor_s@user1 /(2*3.1416))))

</div>

<div align="center" style="margin: 10px">

[<img src="r_viewshed_exposure_example_binary.png" data-border="0" width="601" height="747" alt="Example of r.viewshed.exposure (1)" />](r_viewshed_exposure_example_binary.png)  
*Example of r.viewshed.exposure (1)*

</div>

<div align="center" style="margin: 10px">

[<img src="r_viewshed_exposure_example_solid_angle.png" data-border="0" width="601" height="747" alt="Example of r.viewshed.exposure (2)" />](r_viewshed_exposure_example_solid_angle.png)  
*Example of r.viewshed.exposure (2)*

</div>

## <span id="todo">TODO</span>

- Implement variable exposure source height.
- Implement possibility to switch between absolute and relative values of visual exposure (now absolute).

## <span id="references">REFERENCES</span>

- Cimburova, Z., Blumentrath, S., 2022. Viewshed-based modelling of visual exposure to urban greenery - an efficient GIS tool for practical applications. *Landscape and Urban Planning* 222, 104395. <https://doi.org/10.1016/j.landurbplan.2022.104395>
- Chamberlain, B.C., Meitner, M.J., 2013. A route-based visibility analysis for landscape management. *Landscape and Urban Planning* 111, 13-24. <https://doi.org/10.1016/j.landurbplan.2012.12.004>
- Domingo-Santos, J.M., de Villarán, R.F., Rapp-Arrarás, Í., de Provens, E.C.-P., 2011. The visual exposure in forest and rural landscapes: An algorithm and a GIS tool. *Landscape and Urban Planning* 101, 52-58. <https://doi.org/10.1016/j.landurbplan.2010.11.018>
- Fisher, P., 1994. Probable and fuzzy models of the viewshed operation, in: Worboys, M.F. (Ed.), *Innovations in GIS*. Taylor & Francis, London, pp. 161-176.
- Grêt-Regamey, A., Bishop, I.D., Bebi, P., 2007. Predicting the scenic beauty value of mapped landscape changes in a mountainous region through the use of GIS. *Environment and Planning B: Planning and Design* 34, 50-67. <https://doi.org/10.1068/b32051>
- Ogburn, D.E., 2006. Assessing the level of visibility of cultural objects in past landscapes. *Journal of Archaeological Science* 33, 405-413. <https://doi.org/10.1016/j.jas.2005.08.005>

## <span id="see-also">SEE ALSO</span>

*[r.viewshed](https://grass.osgeo.org/grass-stable/manuals/r.viewshed.html), [r.viewshed.cva](r.viewshed.cva.html), [r.survey](r.survey.html)*

## <span id="authors">AUTHORS</span>

Zofie Cimburova, [NINA](https://www.nina.no)  
Stefan Blumentrath, [NINA](https://www.nina.no)

## SOURCE CODE

Available at: [r.viewshed.exposure source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.viewshed.exposure) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.viewshed.exposure))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
