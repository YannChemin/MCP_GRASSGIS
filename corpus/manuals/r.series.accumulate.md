<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.series.accumulate*** - Makes each output cell value a accumulationfunction of the values assigned to the corresponding cells in the input raster map layers.

## KEYWORDS

[raster](raster.html), [series](topic_series.html), [accumulation](keywords.html#accumulation)

## SYNOPSIS

<div id="name">

**r.series.accumulate**  

</div>

**r.series.accumulate --help**  

<div id="synopsis">

**r.series.accumulate** \[-**nzf**\] \[**basemap**=*name*\] \[**input**=*name*\[,*name*,...\]\] \[**file**=*name*\] **output**=*name* \[**scale**=*float*\] \[**shift**=*float*\] \[**lower**=*name*\] \[**upper**=*name*\] \[**range**=*min,max*\] \[**limits**=*lower,upper*\] \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Propagate NULLs

**-z**  
Do not keep files open

**-f**  
Create a FCELL map (floating point single precision) as output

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

**basemap**=*name*  
Existing map to be added to output

**input**=*name\[,*name*,...\]*  
Name of input raster map(s)

**file**=*name*  
Input file with raster map names, one per line

**output**=*name* **\[required\]**  
Name for output raster map

**scale**=*float*  
Scale factor for input

Default: *1.0*

**shift**=*float*  
Shift factor for input

Default: *0.0*

**lower**=*name*  
The raster map specifying the lower accumulation limit, also called baseline

**upper**=*name*  
The raster map specifying the upper accumulation limit, also called cutoff. Only applied to BEDD computation.

**range**=*min,max*  
Ignore values outside this range

**limits**=*lower,upper*  
Use these limits in case lower and/or upper input maps are not defined

Default: *10,30*

**method**=*string*  
This method will be applied to compute the accumulative values from the input maps

Options: *gdd, bedd, huglin, mean*

Default: *gdd*

**gdd**: Growing Degree Days or Winkler indices

**bedd**: Biologically Effective Degree Days

**huglin**: Huglin Heliothermal index

**mean**: Mean: sum(input maps)/(number of input maps)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.series.accumulate* calculates (accumulated) raster value using growing degree days (GDDs)/Winkler indices's, Biologically Effective Degree Days (BEDD), Huglin heliothermal indices or an average approach from several input maps for a given day. Accumulation of e.g. degree-days to growing degree days (GDDs) can be done by providing a *basemap* with GDDs of the previous day.

The flag **-a** determines the average computation of the input raster maps. In case the flag is not set, the average calculation is:

<div class="code">

        average = (min + max) / 2

</div>

In case the flag was set, the calculation changes to arithmetic mean

<div class="code">

        average = sum(input maps) / (number of input maps)

</div>

**GDD** Growing Degree Days are calculated as

<div class="code">

        gdd = average - lower

</div>

In case the **-a** is set, the Winkler indices are calculated instead of GDD, usually accumulated for the period April 1<sup>st</sup> to October 31<sup>st</sup> (northern hemisphere) or the period October 1<sup>st</sup> to April 30<sup>th</sup> (southern hemisphere).

**BEDDs** Biologically Effective Degree Days are calculated as

<div class="code">

        bedd = average - lower

</div>

with an optional upper *cutoff* applied to the average instead of the temperature values.

The **Huglin heliothermal index** is calculated as

<div class="code">

        huglin = (average + max) / 2 - lower

</div>

usually accumulated for the period April 1<sup>st</sup> to September 30<sup>th</sup> (northern hemisphere) or the period September 1<sup>st</sup> to April 30<sup>th</sup> (southern hemisphere).

**Mean** raster values are calculated as

<div class="code">

        mean = average

</div>

For all the formulas *min* is the minimum value, *max* the maximum value and *average* the average value. The *min*, *max* and *average* values are automatically calculated from the input maps.

The *shift* and *scale* values are applied directly to the input values. The *lower* and *upper* maps, as well as the *range* options are applied to constrain the accumulation. In case the *lower* and *upper* maps are not provided the *limits* option with default values will be applied.

If an existing map is provided with the *basemap* option, the values of this map are added to the output.

## <span id="notes">NOTES</span>

The *scale* and *shift* parameters are used to transform input values with

<div class="code">

        new = old * scale + shift

</div>

With the *-n* flag, any cell for which any of the corresponding input cells are NULL is automatically set to NULL (NULL propagation) and the accumulated value is not calculated.

Negative results are set to 0 (zero).

Without the *-n* flag, all non-NULL cells are used for calculation.

If the *range=* option is given, any values which fall outside that range will be treated as if they were NULL. Note that the range is applied to the scaled and shifted input data. The *range* parameter can be set to *low,high* thresholds: values outside of this range are treated as NULL (i.e., they will be ignored by most aggregates, or will cause the result to be NULL if -n is given). The *low,high* thresholds are floating point, so use *-inf* or *inf* for a single threshold (e.g., *range=0,inf* to ignore negative values, or *range=-inf,-200.4* to ignore values above -200.4).

The maximum number of raster maps that can be processed is given by the user-specific limit of the operating system. For example, the soft limits for users are typically 1024 files. The soft limit can be changed with e.g. `ulimit -n 4096` (UNIX-based operating systems) but it cannot be higher than the hard limit. If the latter is too low, you can as superuser add an entry in:

<div class="code">

    /etc/security/limits.conf
    # <domain>      <type>  <item>         <value>
    your_username  hard    nofile          4096

</div>

This will raise the hard limit to 4096 files. Also have a look at the overall limit of the operating system

<div class="code">

    cat /proc/sys/fs/file-max

</div>

which on modern Linux systems is several 100,000 files.

Use the **-z** flag to analyze large amounts of raster maps without hitting open files limit and the *file* option to avoid hitting the size limit of command line arguments. Note that the computation using the *file* option is slower than with the *input* option. For every single row in the output map(s) all input maps are opened and closed. The amount of RAM will rise linearly with the number of specified input maps. The *input* and *file* options are mutually exclusive: the former is a comma separated list of raster map names and the latter is a text file with a new line separated list of raster map names.

## <span id="examples">EXAMPLES</span>

Example with MODIS Land Surface Temperature, transforming values from Kelvin \* 50 to degrees Celsius:

<div class="code">

    r.series.accumulate in=MOD11A1.Day,MOD11A1.Night,MYD11A1.Day,MYD11A1.Night out=MCD11A1.GDD \
          scale=0.02 shift=-273.15 limits=10,30

</div>

## <span id="see-also">SEE ALSO</span>

*[g.list](g.list.html), [g.region](g.region.html), [r.series](r.series.html), [r.series.interp](r.series.interp.html)*

[Hints for large raster data processing](https://grasswiki.osgeo.org/wiki/Large_raster_data_processing)

## <span id="references">REFERENCES</span>

- Jones, G.V., Duff, A.A., Hall, A., Myers, J.W., 2010. Spatial analysis of climate in winegrape growing regions in the Western United States. Am. J. Enol. Vitic. 61, 313-326.

## <span id="authors">AUTHORS</span>

Markus Metz and Soeren Gebbert (based on r.series)

## SOURCE CODE

Available at: [r.series.accumulate source code](https://github.com/OSGeo/grass/tree/main/raster/r.series.accumulate) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.series.accumulate))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
