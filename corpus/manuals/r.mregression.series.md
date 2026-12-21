<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mregression.series*** - Calculates multiple regression between time series: Y(t) = b1\*X1(t) + ... + bn\*Xn(t).

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [regression](keywords.html#regression)

## SYNOPSIS

<div id="name">

**r.mregression.series**  

</div>

**r.mregression.series --help**  

<div id="synopsis">

**r.mregression.series** **samples**=*string* **result_prefix**=*string* \[**model**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**samples**=*string* **\[required\]**  
File contains list of input and output rasters

**result_prefix**=*string* **\[required\]**  
Prefix for names of result raster (rasters of regression coefficients)

**model**=*string*  
model type: ols (ordinary least squares), rlm (robust linear model)

Default: *ols*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1" class="toc">EXAMPLE 1</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mregression.series* is a module to calculate multiple linear regression parameters between several time series, e.g. NDVI and elevation, precipitation. It s a front-end for models from *python-statmodels* package.

The module makes each output cell value a function of the values assigned to the corresponding cells in the input raster map series.

## <span id="description">DESCRIPTION</span>

The module assumes a simple linear regression of the form

<div class="code">

        Y(t) = b1 * X1(t) + b2 * X2(t) + ... + bn * Xn(t)

</div>

The module uses two models: ordinary least squares and robust linear models.

## <span id="notes">NOTES</span>

The module performs multiple linear regression, use [r.regression.series](r.regression.series.html) for regression with one predictor.

The number of predictor variables (*X* maps) must be the same in each (time) series (see examples below). If the different predictors have different or irregular time intervals, NULL raster maps can be inserted into time series to make time intervals equal.

The list of raster inputs (including NULLs) is passed to the regression function. The function computes the parameters over the non-NULL values, producing a NULL result only if there aren't enough non-NULL values for computing.

## <span id="examples">EXAMPLES</span>

The most important paramether is *samples*; it provides the list of *Y* and *X* maps. The parameter is the name of csv file of the next structure: the first line is a header, other lines provide names of the *Y* and *X* maps. The header contains the names of the input and output variables.

For example the csv file for regression between NDVI and (elevation, precipitation)

<div class="code">

        NDVI = b1*Elevation + b2*Precipitation

</div>

could be the next file:

<div class="code">

    y,elevation,precipipation
    ndvi_1,elev_1,precip_1
    ndvi_2,elev_2,precip_2
    ...
    ndvi_n,elev_n,precip_n

</div>

"ndvi_t" are names of the NDVI rasters, "precip_t" are names of precipitation rasters. The names of the first and the second predictor variables are "elevation" and "precipitation" accordingly.

The second paramether is *result_prefix*. It is used for construction of the coefficient names. For example if result_prefix="coef.", the names of the regression coefficients will be "coef.elevation" and "coef.precipitation".

<div class="code">

    r.mregression.series samples=settings result_prefix="coef."

</div>

If the regression model includes the intercept

<div class="code">

        NDVI = b0 + b1*Elevation + b2*Precipitation

</div>

then the constant map should be used:

<div class="code">

    r.mapcalc "ones = 1.0"

</div>

and the csv file is:

<div class="code">

    y,offset,elevation,precipipation
    ndvi_1,ones,elev_1,precip_1
    ndvi_2,ones,elev_2,precip_2
    ...
    ndvi_n,ones,elev_n,precip_n

</div>

Then the command

<div class="code">

    r.mregression.series samples=settings result_prefix="coef."

</div>

produces three raster maps: "coef.offset", "coef.elevation", "coef.precipitation".

### <span id="example-1">EXAMPLE 1</span>

Create test data for the example. Suppose we have five *Y* maps and 5 pairs of predictor *X* = *(x1, x2)* maps.

Create *X* variables (random numbers):

<div class="code">

    r.mapcalc -s "x11 = rand(0, 20)"
    r.mapcalc -s "x21 = rand(0, 20)"
    r.mapcalc -s "x31 = rand(0, 20)"
    r.mapcalc -s "x41 = rand(0, 20)"
    r.mapcalc -s "x51 = rand(0, 20)"

</div>

<div class="code">

    r.mapcalc -s "x12 = rand(0, 20)"
    r.mapcalc -s "x22 = rand(0, 20)"
    r.mapcalc -s "x32 = rand(0, 20)"
    r.mapcalc -s "x42 = rand(0, 20)"
    r.mapcalc -s "x52 = rand(0, 20)"

</div>

Create constant raster for the intercept:

<div class="code">

    r.mapcalc  "ones = 1.0"

</div>

Suppose *Y* is a linear function of *x1* and *x2* variables plus a random error. (For testing purposes we assume that *Y* = *12 + 5\*x1 + 3\*x2*). Create 5 Y rasters:

<div class="code">

    r.mapcalc -s "y1 = 12 + 5* x11 + 3*x12 + rand(0, 4)"
    r.mapcalc -s "y2 = 12 + 5* x21 + 3*x22 + rand(0, 4)"
    r.mapcalc -s "y3 = 12 + 5* x31 + 3*x32 + rand(0, 4)"
    r.mapcalc -s "y4 = 12 + 5* x41 + 3*x42 + rand(0, 4)"
    r.mapcalc -s "y5 = 12 + 5* x51 + 3*x52 + rand(0, 4)"

</div>

So we have five test rasters *Y* and *X*. Forget for a moment that we know the function and try to find the coeffitients.

Create *samples* csv file:

<div class="code">

    echo "y,bias,x1,x2
    y1,ones,x11,x12
    y2,ones,x21,x22
    y3,ones,x31,x32
    y4,ones,x41,x42
    y5,ones,x51,x52" > settings.csv

</div>

Run the command

<div class="code">

    r.mregression.series samples=settings.csv result_prefix="coef."

</div>

Three raster maps will be created: "coef.bias", "coef.x1", "coef.x2". This rasters contains the fitted coefitients.

## <span id="see-also">SEE ALSO</span>

*[r.regression.series](r.regression.series.html), [r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html), [r.regression.line](https://grass.osgeo.org/grass-stable/manuals/r.regression.line.html), [g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html)*

## <span id="author">AUTHOR</span>

Dmitry Kolesov

## SOURCE CODE

Available at: [r.mregression.series source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mregression.series) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mregression.series))

Latest change: Monday Jun 22 12:53:40 2026 in commit: 425b037ef1e9b0e72e14a0db5b7ba685ba4c21a4

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
