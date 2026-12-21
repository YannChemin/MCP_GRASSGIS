<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.futures.gridvalidation*** - Module for validating land change simulation on a grid

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [accuracy](keywords.html#accuracy), [validation](keywords.html#validation)

## SYNOPSIS

<div id="name">

**r.futures.gridvalidation**  

</div>

**r.futures.gridvalidation --help**  

<div id="synopsis">

**r.futures.gridvalidation** **simulated**=*name* **reference**=*name* \[**original**=*name*\] **output**=*name* \[**region**=*name*\] \[**subregions**=*name*\] **nprocs**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**simulated**=*name* **\[required\]**  
Simulated land use raster

**reference**=*name* **\[required\]**  
Reference land use raster

**original**=*name*  
Original land use raster

Required for kappa simulation

**output**=*name* **\[required\]**  
Vector output with values as attributes

**region**=*name*  
Name of saved region

**subregions**=*name*  
Name of input vector map

Vector areas for validation

**nprocs**=*integer* **\[required\]**  
Number of parallel processes

Default: *1*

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

Tool *r.futures.gridvalidation* allows to validate land change simulation results spatially. It is a wrapper around *[r.futures.validation](r.futures.validation.html)* that computes validation metrics for each cell of a grid or for each polygon of a vector layer. It computes:

- Allocation disagreement (total and per class), see Pontius et al, 2011
- Quantity disagreement (total and per class), see Pontius et al, 2011
- Cohen's Kappa
- Kappa simulation, see van Vliet et al, 2011

When **original** is provided and the input rasters contain only binary categories (0 for undeveloped and 1 for developed), the tool additionally computes change detection metrics (see *[r.futures.validation](r.futures.validation.html)* for details). When more than two categories are present, these metrics are skipped.

The tool operates in two modes:

- **Grid mode** (**region**): A saved region is divided into grid cells and metrics are computed for each cell. Cell size of the region should be larger than the cell size of the current computational region. The output is a point vector layer with each point at the center of a grid cell.
- **Subregion mode** (**subregions**): Metrics are computed for each polygon of the input vector layer. The output is a copy of the input vector with metrics added as attribute columns.

This tool can be used for any number of classes. Input raster **original** represents the initial conditions and is needed for Kappa simulation and for change detection metrics.

## <span id="examples">EXAMPLES</span>

Validate FUTURES output by computing validation metrics on a 5km grid. First, reclassify FUTURES output (where -1 is undeveloped, 0 is initially developed, and 1 to N is the step when a cell became developed) to binary (0 = undeveloped, 1 = developed). Create a file `reclass_rules.txt` with the following content:

<div class="code">

    -1 = 0 undeveloped
    0 thru 1000 = 1 developed

</div>

Then save a region used as a grid and reclassify:

<div class="code">

    g.region res=5000 -a save=grid
    r.reclass input=simulated_2016 output=simulated_2016_reclass rules=reclass_rules.txt

</div>

Run the grid validation:

<div class="code">

    r.futures.gridvalidation simulated=simulated_2016_reclass reference=reference_2016 \
        original=orig_2001 output=validation_grid region=grid nprocs=4

</div>

## <span id="references">REFERENCES</span>

Validation references:

- Robert Gilmore Pontius Jr & Marco Millones (2011). [Death to Kappa: birth of quantity disagreement and allocation disagreement for accuracy assessment](https://doi.org/10.1080/01431161.2011.552923). International Journal of Remote Sensing, 32:15, 4407-4429
- Jasper van Vliet, Arnold K. Bregt, Alex Hagen-Zanker (2011) [Revisiting Kappa to account for change in the accuracy assessment of land-use change models](https://doi.org/10.1016/j.ecolmodel.2011.01.017). Ecological Modelling, Volume 222, Issue 8.

FUTURES references:

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B., Cunniffe, N. J., & Shoemaker, D. A. (2013). *FUTURES: Multilevel Simulations of Emerging Urban-Rural Landscape Structure Using a Stochastic Patch-Growing Algorithm*. Annals of the Association of American Geographers, 103(4), 785-807. DOI: [10.1080/00045608.2012.707591](https://doi.org/10.1080/00045608.2012.707591)
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K. (2015). *Simulating urbanization scenarios reveals tradeoffs between conservation planning strategies*. Landscape and Urban Planning, 136, 28-39. DOI: [10.1016/j.landurbplan.2014.11.011](https://doi.org/10.1016/j.landurbplan.2014.11.011)
- Petrasova, A., Petras, V., Van Berkel, D., Harmon, B. A., Mitasova, H., & Meentemeyer, R. K. (2016). *Open Source Approach to Urban Growth Simulation*. Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., XLI-B7, 953-959. DOI: [10.5194/isprsarchives-XLI-B7-953-2016](https://doi.org/10.5194/isprsarchives-XLI-B7-953-2016)
- Sanchez, G.M., A. Petrasova, A., M.M. Skrip, E.L. Collins, M.A. Lawrimore, J.B. Vogler, A. Terando, J. Vukomanovic, H. Mitasova, and R.K. Meentemeyer (2023). *Spatially interactive modeling of land change identifies location-specific adaptations most likely to lower future flood risk*. Sci Rep 13, 18869. DOI: [10.1038/s41598-023-46195-9](https://doi.org/10.1038/s41598-023-46195-9)

## <span id="see-also">SEE ALSO</span>

*[r.futures.validation](r.futures.validation.html)*, [FUTURES](r.futures.html), *[r.futures.simulation](r.futures.simulation.html)*, *[r.futures.parallelpga](r.futures.parallelpga.html)*, *[r.futures.potential](r.futures.potential.html)*, *[r.futures.potsurface](r.futures.potsurface.html)*, *[r.futures.devpressure](r.futures.devpressure.html)*, *[r.futures.demand](r.futures.demand.html)*, *[r.futures.calib](r.futures.calib.html)*, *[r.sample.category](r.sample.category.html)*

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

Available at: [r.futures.gridvalidation source code](https://github.com/OSGeo/grass-addons/tree/raster/r.futures/r.futures.gridvalidation) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.futures/r.futures.gridvalidation))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
