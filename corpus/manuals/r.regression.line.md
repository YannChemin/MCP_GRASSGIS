<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.regression.line*** - Calculates linear regression from two raster maps: y = a + b\*x.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [regression](keywords.html#regression)

## SYNOPSIS

<div id="name">

**r.regression.line**  

</div>

**r.regression.line --help**  

<div id="synopsis">

**r.regression.line** \[-**g**\] **mapx**=*name* **mapy**=*name* \[**output**=*name*\] **format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Print in shell script style \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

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

**mapx**=*name* **\[required\]**  
Map for x coefficient

**mapy**=*name* **\[required\]**  
Map for y coefficient

**output**=*name*  
ASCII file for storing regression coefficients (output to screen if file not specified).

**format**=*name* **\[required\]**  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Human readable text output

**shell**: shell script style text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.regression.line* calculates a linear regression from two raster maps, according to the formula

<div class="code">

    y = a + b*x

</div>

where

<div class="code">

    x
    y

</div>

represent the input raster maps.

Optionally, it saves regression coefficients as a ASCII file. The result includes the following coefficients: offset/intercept (a) and gain/slope (b), correlation coefficient (R), number of elements (N), means (medX, medY), standard deviations (sdX, sdY), and the F test for testing the significance of the regression model as a whole (F).

## <span id="notes">NOTES</span>

The results for offset/intercept (a) and gain/slope (b) are identical to that obtained from R-stats's lm() function.

## <span id="example">EXAMPLE</span>

Comparison of two DEMs (SRTM and NED, both at 30m resolution), provided in the North Carolina sample dataset:

<div class="code">

    g.region raster=elev_srtm_30m -p
    r.regression.line mapx=elev_ned_30m mapy=elev_srtm_30m
     y = a + b*x
       a (Offset): -1.659279
       b (Gain): 1.043968
       R (sumXY - sumX*sumY/N): 0.894038
       N (Number of elements): 225000
       F (F-test significance): 896093.366283
       meanX (Mean of map1): 110.307571
       sdX (Standard deviation of map1): 20.311998
       meanY (Mean of map2): 113.498292
       sdY (Standard deviation of map2): 23.718307

</div>

Using the script style flag AND *eval* to make results available in the shell:

<div class="code">

    g.region raster=elev_srtm_30m -p
    eval `r.regression.line -g mapx=elev_ned_30m mapy=elev_srtm_30m`

    # print result stored in respective variables
    echo $a
    -1.659279

    echo $b
    1.043968

    echo $R
    0.894038

</div>

## <span id="see-also">SEE ALSO</span>

*[d.correlate](d.correlate.html), [r.regression.multi](r.regression.multi.html), [r.stats](r.stats.html)*

## <span id="authors">AUTHORS</span>

Dr. Agustin Lobo - alobo at ija.csic.es  
Updated to GRASS 5.7 Michael Barton, Arizona State University  
Script style output Markus Neteler  
Conversion to C module Markus Metz

## SOURCE CODE

Available at: [r.regression.line source code](https://github.com/OSGeo/grass/tree/main/raster/r.regression.line) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.regression.line))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
