<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.spectral*** - Displays spectral response at user specified locations in group or images.

## KEYWORDS

[imagery](imagery.html), [querying](topic_querying.html), [raster](keywords.html#raster), [multispectral](keywords.html#multispectral)

## SYNOPSIS

<div id="name">

**i.spectral**  

</div>

**i.spectral --help**  

<div id="synopsis">

**i.spectral** \[-**cgt**\] \[**group**=*name*\] \[**subgroup**=*name*\] \[**raster**=*name*\[,*name*,...\]\] **coordinates**=*east,north*\[,*east,north*,...\] \[**output**=*name*\] \[**format**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Show sampling coordinates instead of numbering in the legend (valid for -g flag)

**-g**  
Use gnuplot for display

**-t**  
output to text file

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

**group**=*name*  
Name of input imagery group

**subgroup**=*name*  
Name of input imagery subgroup

**raster**=*name\[,*name*,...\]*  
Name of input raster map(s)

**coordinates**=*east,north\[,*east,north*,...\]* **\[required\]**  
Coordinates

**output**=*name*  
Name for output image is valid for -g (or text file for -t flag)

**format**=*string*  
Graphics format for output file (valid for -g flag)

Options: *png, eps, svg*

Default: *png*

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

*i.spectral* displays spectral response at user specified locations in images.

## <span id="notes">NOTES</span>

This script requires the launch of one of the supported monitors (cairo, png, ps) or gnuplot to be installed.

## <span id="example">EXAMPLE</span>

Analysis of LANDSAT TM7 channels (North Carolina dataset):

<div class="code">

    g.region raster=lsat7_2002_10 -p
    i.spectral -g raster=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70 \
               coordinates=636069,215440,637958,223393,633277,223605

</div>

<img src="i_spectral.png" data-border="1" />  
Spectral plot of 3 different land cover types: (1) water, (2) green vegetation, and (3) highway

North Carolina sample dataset:

<div class="code">

    g.region raster=lsat7_2002_10 -p
    LIST=`g.list type=raster pattern="lsat7_2002_[1-5,7]0" separator=","`
    d.mon start=cairo output=plot.png
    i.spectral raster=$LIST coordinates=637502.25,221744.25
    d.mon stop=cairo

</div>

This will search all LANDSAT map for 2002 but select only the B, G, R, NIR, and MIR channels.

## <span id="see-also">SEE ALSO</span>

*[d.where](d.where.html), [r.what](r.what.html), [Cairo driver](cairodriver.html), [PNG driver](pngdriver.html), [PS driver (Postscript)](psdriver.html)*

## <span id="authors">AUTHORS</span>

Markus Neteler  
Francesco Pirotti

## SOURCE CODE

Available at: [i.spectral source code](https://github.com/OSGeo/grass/tree/main/scripts/i.spectral) ([history](https://github.com/OSGeo/grass/commits/main/scripts/i.spectral))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
