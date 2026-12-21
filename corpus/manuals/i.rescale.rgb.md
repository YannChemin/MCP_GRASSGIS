<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.rescale.rgb*** - Rescales raster values for optimized RGB visualization.

## KEYWORDS

[raster](raster.html), [RGB](topic_RGB.html), [satellite](keywords.html#satellite), [colors](keywords.html#colors)

## SYNOPSIS

<div id="name">

**i.rescale.rgb**  

</div>

**i.rescale.rgb --help**  

<div id="synopsis">

**i.rescale.rgb** \[-**f**\] **red**=*name* **green**=*name* **blue**=*name* **output**=*string* \[**lower_percentile**=*integer*\] \[**upper_percentile**=*integer*\] \[**output_range**=*string*\] \[**suffix**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Allow floating point values in output rasters (default is integer)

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

**red**=*name* **\[required\]**  
Name raster for red channel

Name of input raster map

**green**=*name* **\[required\]**  
Name raster for green channel

Name of input raster map

**blue**=*name* **\[required\]**  
Name raster for blue channel

Name of input raster map

**output**=*string* **\[required\]**  
Name of output group

**lower_percentile**=*integer*  
Lower percentile for raster reclassification (percent)

Options: *1-100*

Default: *2*

**upper_percentile**=*integer*  
Upper percentile for raster reclassification (percent)

Options: *1-100*

Default: *98*

**output_range**=*string*  
Output raster value range in format \<min,max\>

Default: *0,255*

**suffix**=*string*  
Suffix to be added to each reclassified raster (added with underscore)

Default: *reclassified*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.rescale.rgb* is a GRASS addon that works similar to [i.colors.enhance](i.colors.enhance.html) but changes and rescales the actual raster values and not the corresponding color table. This is only useful for visualization purposes outside of GRASS GIS. The created group can be used as **r.out.gdal** input parameter for the multi-band export.

## <span id="examples">EXAMPLES</span>

Optimize the raster values of three input bands for RGB visualization; enhance contrast by limiting input data to the area between the 2% and 98% percentile:

<div class="code">

    i.rescale.rgb red=red_channel green=green_channel blue=blue_channel output=output_group lower_percentile=2 upper_percentile=98

</div>

In case of export to Byte type with no-data (NULL) values being present, the way to go is rescaling to 0..254 range (rather than the default 0..255 range):

<div class="code">

    i.rescale.rgb red=red_channel green=green_channel blue=blue_channel output=output_group output_range=0,254 lower_percentile=2 upper_percentile=98

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](r.mapcalc.html), [i.colors.enhance](i.colors.enhance.html)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [i.rescale.rgb source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/i.rescale.rgb) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/i.rescale.rgb))

Latest change: Wednesday Oct 28 17:32:34 2026 in commit: 7a413b7a65e577b2702b9281c6b79bef55faf471

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
