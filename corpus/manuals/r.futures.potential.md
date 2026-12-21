<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.futures.potential*** - Module for computing development potential as input to r.futures.pga

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html)

## SYNOPSIS

<div id="name">

**r.futures.potential**  

</div>

**r.futures.potential --help**  

<div id="synopsis">

**r.futures.potential** \[-**d**\] **input**=*name* **output**=*name* \[**separator**=*character*\] **columns**=*name*\[,*name*,...\] **developed_column**=*name* **subregions_column**=*name* \[**random_column**=*string*\] \[**fixed_columns**=*string*\[,*string*,...\]\] \[**min_variables**=*integer*\] \[**max_variables**=*integer*\] **nprocs**=*integer* \[**dredge_output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Use dredge function to find best model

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
Name of input vector map

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Output Potential file

**separator**=*character*  
Separator used in output file

Special characters: pipe, comma, space, tab, newline

Default: *comma*

**columns**=*name\[,*name*,...\]* **\[required\]**  
Names of attribute columns representing sampled predictors

**developed_column**=*name* **\[required\]**  
Name of attribute column representing development

**subregions_column**=*name* **\[required\]**  
Name of attribute column representing subregions

**random_column**=*string*  
Random effect predictor

**fixed_columns**=*string\[,*string*,...\]*  
Predictor columns that will be used for all models when dredging

**min_variables**=*integer*  
Minimum number of predictors considered

Options: *1-20*

Default: *1*

**max_variables**=*integer*  
Maximum number of predictors considered

Options: *1-20*

**nprocs**=*integer* **\[required\]**  
Number of parallel processes for dredging

Options: *1-50*

Default: *1*

**dredge_output**=*name*  
Output CSV file summarizing all models

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#format" class="toc">Format</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Module *r.futures.potential* implements POTENTIAL submodel as a part of [FUTURES](r.futures.html) land change model. POTENTIAL is implemented using a set of coefficients that relate a selection of site suitability factors to the probability of a place becoming developed. This is implemented using the parameter table in combination with maps of those site suitability factors (mapped predictors). The coefficients are obtained by conducting multilevel logistic regression in R with package [lme4](https://cran.r-project.org/web/packages/lme4/index.html) where the coefficients may vary by subregions. The best model is selected automatically using `dredge` function from package [MuMIn](https://cran.r-project.org/web/packages/MuMIn/index.html) (which has numerous caveats).

Module *r.futures.potential* can run it two modes. Without the **-d** flag, it uses all the given predictors to construct the model. With **-d** flag, it evaluates all the different combinations of predictors and picks the best one based on AIC.

### <span id="format">Format</span>

The format of the output file is a CSV file (use option **separator** to change default separator comma). The header contains the names of the predictor maps and the first column contains the identifiers of the subregions. The order of columns is important, the second column represents intercept, the third development pressure and then the predictors. Therefore the development pressure column must be specified as the first column in option **columns**.

    ID,Intercept,devpressure_0_5,slope,road_dens_perc,forest_smooth_perc,...
    37037,-1.873,12.595,-0.0758,0.0907,-0.0223,...
    37063,-2.039,12.595,-0.0758,0.0907,-0.0223,...
    37069,-1.795,12.595,-0.0758,0.0907,-0.0223,...
    37077,-1.264,12.595,-0.0758,0.0907,-0.0223,...
    37085,-1.925,12.595,-0.0758,0.0907,-0.0223,...
    ...

## <span id="notes">NOTES</span>

Note that this module is designed to automate the FUTURES workflow by brute-force selection of model, which has numerous caveats.

In case there is only one subregion, R function *glm* is used instead of *glmer*.

## <span id="references">REFERENCES</span>

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B., Cunniffe, N. J., & Shoemaker, D. A. (2013). *FUTURES: Multilevel Simulations of Emerging Urban-Rural Landscape Structure Using a Stochastic Patch-Growing Algorithm*. Annals of the Association of American Geographers, 103(4), 785-807. DOI: [10.1080/00045608.2012.707591](https://doi.org/10.1080/00045608.2012.707591)
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K. (2015). *Simulating urbanization scenarios reveals tradeoffs between conservation planning strategies*. Landscape and Urban Planning, 136, 28-39. DOI: [10.1016/j.landurbplan.2014.11.011](https://doi.org/10.1016/j.landurbplan.2014.11.011)
- Petrasova, A., Petras, V., Van Berkel, D., Harmon, B. A., Mitasova, H., & Meentemeyer, R. K. (2016). *Open Source Approach to Urban Growth Simulation*. Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., XLI-B7, 953-959. DOI: [10.5194/isprsarchives-XLI-B7-953-2016](https://doi.org/10.5194/isprsarchives-XLI-B7-953-2016)
- Sanchez, G.M., A. Petrasova, A., M.M. Skrip, E.L. Collins, M.A. Lawrimore, J.B. Vogler, A. Terando, J. Vukomanovic, H. Mitasova, and R.K. Meentemeyer (2023). *Spatially interactive modeling of land change identifies location-specific adaptations most likely to lower future flood risk*. Sci Rep 13, 18869. DOI: [10.1038/s41598-023-46195-9](https://doi.org/10.1038/s41598-023-46195-9)

## <span id="see-also">SEE ALSO</span>

[FUTURES](r.futures.html), *[r.futures.simulation](r.futures.simulation.html)*, *[r.futures.parallelpga](r.futures.parallelpga.html)*, *[r.futures.devpressure](r.futures.devpressure.html)*, *[r.futures.potsurface](r.futures.potsurface.html)*, *[r.futures.demand](r.futures.demand.html)*, *[r.futures.calib](r.futures.calib.html)*, *[r.futures.gridvalidation](r.futures.gridvalidation.html)*, *[r.futures.validation](r.futures.validation.html)*, *[r.sample.category](r.sample.category.html)*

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

Available at: [r.futures.potential source code](https://github.com/OSGeo/grass-addons/tree/raster/r.futures/r.futures.potential) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.futures/r.futures.potential))

Latest change: Friday Apr 17 16:26:46 2026 in commit: bc11ef4ff4ec4adc9e7936158549a9868d09a1d9

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
