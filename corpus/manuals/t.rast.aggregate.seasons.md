<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.aggregate.seasons*** - Calculates seasonal data according to astronomical seasons.

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [aggregation](keywords.html#aggregation), [series](keywords.html#series)

## SYNOPSIS

<div id="name">

**t.rast.aggregate.seasons**  

</div>

**t.rast.aggregate.seasons --help**  

<div id="synopsis">

**t.rast.aggregate.seasons** \[-**nm**\] **input**=*name* \[**output**=*name*\] \[**years**=*string*\[,*string*,...\]\] **basename**=*string* **method**=*string* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Register Null maps

**-m**  
Use meteorological seasons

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
Name of the input space time raster dataset

**output**=*name*  
The name of a singular space time raster dataset

Using this option all the yearly space time raster datasets will be merged in a singular space time raster dataset

**years**=*string\[,*string*,...\]*  
List of years, separator may be comma (list) or minus (range)

**basename**=*string* **\[required\]**  
Basename of the new generated output maps and space time raster datasets if output option is not used

A numerical suffix separated by an underscore will be attached to create a unique identifier

**method**=*string* **\[required\]**  
Aggregate operation to be performed on the raster maps

Options: *average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis*

Default: *average*

**nprocs**=*integer*  
Number of processes to run in parallel

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

***t.rast.aggregate.seasons*** aggregates an input space time raster dataset at astronomical or meteorological seasons level using a statistical method selected by the user. It uses [t.rast.aggregate.ds](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.ds.html) to detect and copy the seasons granularity. Astronomical seasons are defined as:

- *Spring* 20 March - 21 June
- *Summer* 21 June - 20 September
- *Autumn* 20 September - 21 December
- *Winter* 21 December - 20 March (following year)

  
Meteorological seasons are defined as:

- *Spring* 1 March - 31 May
- *Summer* 1 June - 30 August
- *Autumn* 1 September - 30 November
- *Winter* 1 December - 28/29 February (following year)

Using the *output* option it will create a unified space time raster dataset with the name set in this option, otherwise it will create a space time raster dataset for each year in the input space time raster dataset.

## <span id="examples">EXAMPLES</span>

Calculate seasonal data from an input space time raster dataset with a unified output space time raster dataset

<div class="code">

        t.rast.aggregate.seasons input=mystrds basename=mystrds_seasons output=outstrds

</div>

Calculate seasonal data from an input space time raster dataset with yearly output space time raster datasets

<div class="code">

        t.rast.aggregate.seasons input=mystrds basename=mystrds_seasons

</div>

Calculate meteorologica seasonal data from an input space time raster dataset with a unified output space time raster dataset for a selected year

<div class="code">

    t.rast.aggregate.seasons -m input=mystrds basename=mystrds_seasons_meteo \
        output=outstrds_meteo year=2014

</div>

## <span id="notes">NOTES</span>

If one of the season is not fully covered by the input space time raster dataset that season will not be created by the module. For example if you have a daily space time raster dataset for just one year it will create only raster maps for 3 seasons (Spring, Summer, Autumn), the Winter one will be avoided since your input space time raster dataset as data only until the end of the year but it miss the data from January to March.

## <span id="see-also">SEE ALSO</span>

*[t.rast.aggregate.ds](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.ds.html), [r.null](https://grass.osgeo.org/grass-stable/manuals/r.series.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach

## SOURCE CODE

Available at: [t.rast.aggregate.seasons source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.aggregate.seasons) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.aggregate.seasons))

Latest change: Saturday Jul 18 20:15:59 2026 in commit: a413cbceec8fe2f97afe65ebda6935147b5dfadf

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
