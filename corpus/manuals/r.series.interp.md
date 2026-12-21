<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.series.interp*** - Interpolates raster maps located (temporal or spatial) in between input raster maps at specific sampling positions.

## KEYWORDS

[raster](raster.html), [series](topic_series.html), [interpolation](keywords.html#interpolation)

## SYNOPSIS

<div id="name">

**r.series.interp**  

</div>

**r.series.interp --help**  

<div id="synopsis">

**r.series.interp** \[**input**=*name*\[,*name*,...\]\] \[**datapos**=*float*\[,*float*,...\]\] \[**infile**=*name*\] \[**output**=*name*\[,*name*,...\]\] \[**samplingpos**=*float*\[,*float*,...\]\] \[**outfile**=*name*\] \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name\[,*name*,...\]*  
Name of input raster map(s)

**datapos**=*float\[,*float*,...\]*  
Data point position for each input map

**infile**=*name*  
Input file with one input raster map name and data point position per line, field separator between name and sample point is \|

**output**=*name\[,*name*,...\]*  
Name for output raster map

**samplingpos**=*float\[,*float*,...\]*  
Sampling point position for each output map

**outfile**=*name*  
Input file with one output raster map name and sample point position per line, field separator between name and sample point is \|

**method**=*string*  
Interpolation method, currently only linear interpolation is supported

Options: *linear*

Default: *linear*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.series.interp* interpolates new raster maps located temporal or spatial in between existing raster maps. The interpolation is performed at specific sampling positions. The sampling position for each output map must be specified, as well as the data position of the input maps. The following interpolation methods are supported.

- linear: Linear interpolation. At least two input maps and data positions are required.

## <span id="examples">EXAMPLES</span>

Interpolate linear three new maps at 3 sampling positions in the interval (0.0;1.0)  
First prepare the input maps:  

<div class="code">

    g.region s=0 n=80 w=0 e=120 b=0 t=50 res=10 res3=10 -p3

    r.mapcalc expr="prec_1 = 100"
    r.mapcalc expr="prec_5 = 500"

</div>

Interpolate

<div class="code">

    r.series.interp --v input=prec_1,prec_5 datapos=0.0,1.0 \
                      output=prec_2,prec_3,prec_4 samplingpos=0.25,0.5,0.75 \
                      method=linear

</div>

Interpolate using the file option. First prepare the input file:  

<div class="code">

    echo "prec_2|0.25
    prec_3|0.5
    prec_4|0.75" >> outfile.txt

</div>

Interpolate:

<div class="code">

    r.series.interp --v input=prec_1,prec_5 datapos=0.0,1.0 file=outfile.txt method=linear

</div>

The resulting maps will have the values 200, 300 and 400.

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.series](r.series.html), [r.series.accumulate](r.series.accumulate.html)*

[Hints for large raster data processing](https://grasswiki.osgeo.org/wiki/Large_raster_data_processing)

## <span id="author">AUTHOR</span>

Sören Gebbert

## SOURCE CODE

Available at: [r.series.interp source code](https://github.com/OSGeo/grass/tree/main/raster/r.series.interp) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.series.interp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
