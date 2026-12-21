<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.rgb.his*** - Transforms raster maps from RGB (Red-Green-Blue) color space to HIS (Hue-Intensity-Saturation) color space.

## KEYWORDS

[imagery](imagery.html), [color transformation](topic_color_transformation.html), [RGB](keywords.html#RGB), [HIS](keywords.html#HIS), [IHS](keywords.html#IHS)

## SYNOPSIS

<div id="name">

**i.rgb.his**  

</div>

**i.rgb.his --help**  

<div id="synopsis">

**i.rgb.his** **red**=*name* **green**=*name* **blue**=*name* **hue**=*name* **intensity**=*name* **saturation**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**red**=*name* **\[required\]**  
Name of input raster map (red)

**green**=*name* **\[required\]**  
Name of input raster map (green)

**blue**=*name* **\[required\]**  
Name of input raster map (blue)

**hue**=*name* **\[required\]**  
Name for output raster map (hue)

**intensity**=*name* **\[required\]**  
Name for output raster map (intensity)

**saturation**=*name* **\[required\]**  
Name for output raster map (saturation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.rgb.his* is an image processing program that processes three input raster map layers as red, green, and blue components and produces three output raster map layers representing the hue, intensity, and saturation of the data. The output raster map layers are created by a standard red-green-blue (RGB) to hue-intensity-saturation (HIS) color transformation. Each output raster map layer is given a linear gray scale color table. The current geographic region definition and mask settings are respected.

## <span id="see-also">SEE ALSO</span>

*[i.his.rgb](i.his.rgb.html)*

## <span id="author">AUTHOR</span>

David Satnik, GIS Laboratory, Central Washington University,  
with acknowledgements to Ali Vali, Space Research Center, for the core routine.

## SOURCE CODE

Available at: [i.rgb.his source code](https://github.com/OSGeo/grass/tree/main/imagery/i.rgb.his) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.rgb.his))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
