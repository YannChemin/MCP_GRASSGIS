<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.futures.potsurface*** - Module for computing development potential surface from CSV file created by r.futures.potential and predictors

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html)

## SYNOPSIS

<div id="name">

**r.futures.potsurface**  

</div>

**r.futures.potsurface --help**  

<div id="synopsis">

**r.futures.potsurface** **input**=*name* **subregions**=*name* **output**=*name* \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
CSV file with coefficients

**subregions**=*name* **\[required\]**  
Raster map of subregions

**output**=*name* **\[required\]**  
Output probability raster

**separator**=*character*  
Separator used in input CSV file

Special characters: pipe, comma, space, tab, newline

Default: *comma*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Module *r.futures.potsurface* is a support tool for computing development probability surface based on maps and coefficients selected by *[r.futures.potential](r.futures.potential.html)*. It computes the initial probability surface used in the patch growing algorithm in *[r.futures.simulation](r.futures.simulation.html)*. It is not necessary to use this module, however it is useful to inspect the potential surface to better understand the input data and how the predictors influence the probability. The values range from 0 (unlikely to be developed) to 1 (high probability of development).

The inputs are the output file from *[r.futures.potential](r.futures.potential.html)* and the name of the **subregions** raster map.

## <span id="examples">EXAMPLES</span>

<div class="code">

    r.futures.potsurface input=potential.csv subregions=counties output=pot_surface

</div>

![Illustration of a potential surface in 3D, with a raster of the developed cells (in red) and undeveloped cells (in green) draped onto the surface.](r_futures_potsurface.png)

Figure: We can visualize the potential surface in 3D and drape raster representing developed (red) and undeveloped (green) cells over it.

## <span id="references">REFERENCES</span>

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B., Cunniffe, N. J., & Shoemaker, D. A. (2013). *FUTURES: Multilevel Simulations of Emerging Urban-Rural Landscape Structure Using a Stochastic Patch-Growing Algorithm*. Annals of the Association of American Geographers, 103(4), 785-807. DOI: [10.1080/00045608.2012.707591](https://doi.org/10.1080/00045608.2012.707591)
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K. (2015). *Simulating urbanization scenarios reveals tradeoffs between conservation planning strategies*. Landscape and Urban Planning, 136, 28-39. DOI: [10.1016/j.landurbplan.2014.11.011](https://doi.org/10.1016/j.landurbplan.2014.11.011)
- Petrasova, A., Petras, V., Van Berkel, D., Harmon, B. A., Mitasova, H., & Meentemeyer, R. K. (2016). *Open Source Approach to Urban Growth Simulation*. Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., XLI-B7, 953-959. DOI: [10.5194/isprsarchives-XLI-B7-953-2016](https://doi.org/10.5194/isprsarchives-XLI-B7-953-2016)
- Sanchez, G.M., A. Petrasova, A., M.M. Skrip, E.L. Collins, M.A. Lawrimore, J.B. Vogler, A. Terando, J. Vukomanovic, H. Mitasova, and R.K. Meentemeyer (2023). *Spatially interactive modeling of land change identifies location-specific adaptations most likely to lower future flood risk*. Sci Rep 13, 18869. DOI: [10.1038/s41598-023-46195-9](https://doi.org/10.1038/s41598-023-46195-9)

## <span id="see-also">SEE ALSO</span>

[FUTURES](r.futures.html), *[r.futures.simulation](r.futures.simulation.html)*, *[r.futures.parallelpga](r.futures.parallelpga.html)*, *[r.futures.potential](r.futures.potential.html)*, *[r.futures.devpressure](r.futures.devpressure.html)*, *[r.futures.demand](r.futures.demand.html)*, *[r.futures.calib](r.futures.calib.html)*, *[r.futures.gridvalidation](r.futures.gridvalidation.html)*, *[r.futures.validation](r.futures.validation.html)*, *[r.sample.category](r.sample.category.html)*

## <span id="authors">AUTHORS</span>

*Corresponding author:*  
Anna Petrasova, akratoc ncsu edu, [Center for Geospatial Analytics, NCSU](https://geospatial.ncsu.edu/)

*Original standalone version:*  
Ross K. Meentemeyer,  
Wenwu Tang,  
Monica A. Dorning,  
John B. Vogler,  
Nik J. Cunniffe,  
Douglas A. Shoemaker  
(Department of Geography and Earth Sciences, UNC Charlotte)  
Jennifer A. Koch ([Center for Geospatial Analytics, NCSU](https://geospatial.ncsu.edu/))

*Port to GRASS and GRASS-specific additions:*  
Vaclav Petras, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

*Development pressure, demand, calibration, validation, preprocessing tools and maintenance:*  
Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

*Climate forcing submodel:*  
Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)  
Georgina Sanchez, [Center for Geospatial Analytics, NCSU](https://geospatial.ncsu.edu/)

*Zoning:*  
Margaret Lawrimore, [Center for Geospatial Analytics, NCSU](https://geospatial.ncsu.edu/)  
Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.futures.potsurface source code](https://github.com/OSGeo/grass-addons/tree/raster/r.futures/r.futures.potsurface) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.futures/r.futures.potsurface))

Latest change: Friday Apr 17 16:26:46 2026 in commit: bc11ef4ff4ec4adc9e7936158549a9868d09a1d9

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
