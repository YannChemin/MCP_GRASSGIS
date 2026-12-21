<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.regression.series*** - Makes each output cell value a function of the values assigned to the corresponding cells in the input raster map layers.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [series](keywords.html#series), [regression](keywords.html#regression)

## SYNOPSIS

<div id="name">

**r.regression.series**  

</div>

**r.regression.series --help**  

<div id="synopsis">

**r.regression.series** \[-**n**\] **xseries**=*name*\[,*name*,...\] **yseries**=*name*\[,*name*,...\] **output**=*name*\[,*name*,...\] **method**=*string*\[,*string*,...\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Propagate NULLs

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

**xseries**=*name\[,*name*,...\]* **\[required\]**  
Name of input raster map(s)

**yseries**=*name\[,*name*,...\]* **\[required\]**  
Name of input raster map(s)

**output**=*name\[,*name*,...\]* **\[required\]**  
Name for output raster map

**method**=*string\[,*string*,...\]* **\[required\]**  
Regression parameters

Options: *slope, offset, corcoef, rsq, adjrsq, f, t*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.regression.series* is a module to calculate linear regression parameters between two time series, e.g. NDVI and precipitation.

The module makes each output cell value a function of the values assigned to the corresponding cells in the two input raster map series. Following methods are available:

- offset: Linear regression offset
- slope: Linear regression slope
- corcoef: Correlation Coefficent R
- rsq: Coefficient of determination = R squared
- adjrsq: Adjusted coefficient of determination
- f: F statistic
- t: T statistic

## <span id="description">DESCRIPTION</span>

The module assumes a simple linear regression of the form

<div class="code">

        y = a + b * x

</div>

*offset* is equivalent to *a* in the above equation, also referred to as constant or intercept.

*slope* is equivalent to *b* in the above equation.

*corcoef* is the correlation coefficient R with a theoretical range of -1,1.

*rsq* is the coefficient of determination, equivalent to the squared correlation coefficient R<sup>2</sup>.

*adjrsq* is the coefficient of determination adjusted for the number of samples, i.e. number of input maps per series.

*f* is the value of the F statistic.

*t* is the value of the T statistic.

## <span id="notes">NOTES</span>

The number of maps in *xseries* and *yseries* must be identical.

With *-n* flag, any cell for which any of the corresponding input cells are NULL is automatically set to NULL (NULL propagation). The aggregate function is not called, so all methods behave this way with respect to the *-n* flag.

Without *-n* flag, the complete list of inputs for each cell (including NULLs) is passed to the function. Individual functions can handle data as they choose. Mostly, they just compute the parameter over the non-NULL values, producing a NULL result only if all inputs are NULL.

Linear regression (slope, offset, coefficient of determination) requires an equal number of *xseries* and *yseries* maps. If the different time series have irregular time intervals, NULL raster maps can be inserted into time series to make time intervals equal (see example).

The maximum number of raster maps to be processed is limited by the operating system. For example, both the hard and soft limits are typically 1024. The soft limit can be changed with e.g. `ulimit -n 1500` (UNIX-based operating systems) but not higher than the hard limit. If it is too low, you can as superuser add an entry in

<div class="code">

    /etc/security/limits.conf
    # <domain>      <type>  <item>         <value>
    your_username  hard    nofile          1500

</div>

This would raise the hard limit to 1500 file. Be warned that more files open need more RAM.

## <span id="examples">EXAMPLES</span>

Using *r.regression.series* with wildcards:  

<div class="code">

    r.regression.series xseries="`g.list pattern='insitu_data.*' sep=,`" \
         yseries="`g.list pattern='invivo_data.*' sep=,`" \
             output=insitu_data.rsquared method=rsq

</div>

Note the *g.list* module also supports regular expressions for selecting map names.

Example for multiple parameters to be computed in one run (3 resulting parameters from 8 input maps, 4 maps per time series):

<div class="code">

    r.regression.series x=xone,xtwo,xthree,xfour y=yone,ytwo,ythree,yfour \
        out=res_offset,res_slope,res_adjrsq meth=offset,slope,adjrsq

</div>

## <span id="see-also">SEE ALSO</span>

*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html), [r.regression.line](https://grass.osgeo.org/grass-stable/manuals/r.regression.line.html), [r.regression.multi](https://grass.osgeo.org/grass-stable/manuals/r.regression.multi.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [r.regression.series source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.regression.series) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.regression.series))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
