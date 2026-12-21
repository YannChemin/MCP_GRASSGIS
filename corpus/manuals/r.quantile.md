<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.quantile*** - Compute quantiles using two passes.

## KEYWORDS

[raster](raster.html), [algebra](topic_algebra.html), [statistics](keywords.html#statistics), [percentile](keywords.html#percentile), [quantile](keywords.html#quantile)

## SYNOPSIS

<div id="name">

**r.quantile**  

</div>

**r.quantile --help**  

<div id="synopsis">

**r.quantile** \[-**r**\] **input**=*name* \[**quantiles**=*integer*\] \[**percentiles**=*float*\[,*float*,...\]\] \[**bins**=*integer*\] \[**file**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Generate recode rules based on quantile-defined intervals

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

**quantiles**=*integer*  
Number of quantiles

Default: *4*

**percentiles**=*float\[,*float*,...\]*  
List of percentiles

**bins**=*integer*  
Number of bins to use

Default: *1000000*

**file**=*name*  
Name for output file (if omitted or "-" output to stdout)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.quantile* computes quantiles in a manner suitable for use with large amounts of data. It is using two passes.

## <span id="notes">NOTES</span>

Quantiles are calculated following algorithm 7 from Hyndman and Fan (1996), which is also the default in R and numpy.

## <span id="example">EXAMPLE</span>

Calculation of elevation quantiles (printed to standard-out):

<div class="code">

    g.region raster=elevation -p
    r.quantile input=elevation percentiles=0.1,1,10,25,50,75,90,99,99.9

</div>

The output of *r.quantile* can be used for quantile classification:

<div class="code">

    g.region raster=elevation -p
    r.quantile elevation quantiles=5 -r --quiet | r.recode elevation \
               out=elev_quant5 rules=-

</div>

## <span id="references">REFERENCES</span>

- Hyndman and Fan (1996) *Sample Quantiles in Statistical Packages*, **American Statistician**. American Statistical Association. 50 (4): 361-365. DOI: [10.2307/2684934](https://doi.org/10.2307/2684934%3E10.2307/2684934)
- [*Engineering Statistics Handbook: Percentile*](https://www.itl.nist.gov/div898/handbook/prc/section2/prc262.htm), NIST

## <span id="see-also">SEE ALSO</span>

*[r.mode](r.mode.html), [r.quant](r.quant.html), [r.recode](r.recode.html), [r.series](r.series.html), [r.stats](r.stats.html), [r.stats.quantile](r.stats.quantile.html), [r.stats.zonal](r.stats.zonal.html), [r.statistics](r.statistics.html), [r.univar](r.univar.html), [v.rast.stats](v.rast.stats.html)*

## <span id="authors">AUTHORS</span>

Glynn Clements  
Markus Metz

## SOURCE CODE

Available at: [r.quantile source code](https://github.com/OSGeo/grass/tree/main/raster/r.quantile) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.quantile))

Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
