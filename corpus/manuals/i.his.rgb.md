<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.his.rgb*** - Transforms raster maps from HIS (Hue-Intensity-Saturation) color space to RGB (Red-Green-Blue) color space.

## KEYWORDS

[imagery](imagery.html), [color transformation](topic_color_transformation.html), [RGB](keywords.html#RGB), [HIS](keywords.html#HIS), [IHS](keywords.html#IHS)

## SYNOPSIS

<div id="name">

**i.his.rgb**  

</div>

**i.his.rgb --help**  

<div id="synopsis">

**i.his.rgb** **hue**=*name* **intensity**=*name* **saturation**=*name* **red**=*name* **green**=*name* **blue**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**hue**=*name* **\[required\]**  
Name of input raster map (hue)

**intensity**=*name* **\[required\]**  
Name of input raster map (intensity)

**saturation**=*name* **\[required\]**  
Name of input raster map (saturation)

**red**=*name* **\[required\]**  
Name for output raster map (red)

**green**=*name* **\[required\]**  
Name for output raster map (green)

**blue**=*name* **\[required\]**  
Name for output raster map (blue)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.his.rgb* is an image processing program that processes three input raster map layers as hue, intensity and saturation components and produces three output raster map layers representing the red, green and blue components of this data. The output raster map layers are created by a standard hue-intensity-saturation (HIS) to red-green-blue (RGB) color transformation. Each output raster map layer is given a linear gray scale color table. The current geographic region and mask settings are respected.

## <span id="notes">NOTES</span>

It is not possible to process three bands with *i.his.rgb* and then exactly recover the original bands with *i.rgb.his*. This is due to loss of precision because of integer computations and rounding. Tests have shown that more than 70% of the original cell values will be reproduced exactly after transformation in both directions and that 99% will be within plus or minus 1. A few cell values may differ significantly from their original values.

## <span id="see-also">SEE ALSO</span>

*[i.rgb.his](i.rgb.his.html), [r.colors](r.colors.html)*

## <span id="author">AUTHOR</span>

David Satnik, GIS Laboratory, Central Washington University

with acknowledgements to Ali Vali, Univ. of Texas Space Research Center, for the core routine.

## SOURCE CODE

Available at: [i.his.rgb source code](https://github.com/OSGeo/grass/tree/main/imagery/i.his.rgb) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.his.rgb))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
