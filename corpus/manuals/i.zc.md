<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.zc*** - Zero-crossing "edge detection" raster function for image processing.

## KEYWORDS

[imagery](imagery.html), [edges](topic_edges.html)

## SYNOPSIS

<div id="name">

**i.zc**  

</div>

**i.zc --help**  

<div id="synopsis">

**i.zc** **input**=*string* **output**=*string* \[**width**=*integer*\] \[**threshold**=*float*\] \[**orientations**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string* **\[required\]**  
Name of input raster map

**output**=*string* **\[required\]**  
Zero crossing raster map

**width**=*integer*  
x-y extent of the Gaussian filter

Default: *9*

**threshold**=*float*  
Sensitivity of Gaussian filter

Default: *1.0*

**orientations**=*integer*  
Number of azimuth directions categorized

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.zc* is an image processing module used for edge detection. The raster map produced shows the location of "boundaries" on the input map. Boundaries tend to be found in regions of changing cell values and tend to run perpendicular to the direction of the slope. The algorithm used for edge detection is one of the "zero-crossing" algorithms and is discussed briefly below.

## <span id="notes">NOTES</span>

The procedure to find the "edges" in the image is as follows:

1.  The Fourier transform of the image is taken,
2.  The Fourier transform of the Laplacian of a two-dimensional Gaussian function is used to filter the transformed image,
3.  The result is run through an inverse Fourier transform,
4.  The resulting image is traversed in search of places where the image changes from positive to negative or from negative to positive,
5.  Each cell in the map where the value crosses zero (with a change in value greater than the threshold value) is marked as an edge and an orientation is assigned to it. The resulting raster map layer is output.

The **width=** parameter determines the x-y extent of the Gaussian filter. The default value is **9**; higher and lower values can be tested by the user. Increasing the width will result in finding "edges" representing more gradual changes in cell values.

The **threshold=** parameter determines the "sensitivity" of the Gaussian filter. The default value is **1**; higher and lower values can be tested by the user. Increasing the threshold value will result in fewer edges being found.

The **orientations=** value is the number of azimuth directions the cells on the output raster map layer are categorized into (similar to the aspect raster map layer produced by *[r.slope.aspect](r.slope.aspect.html)*. For example, a value of **16** would result in detected edges being categorized into one of 16 bins depending on the direction of the edge at that point.

The current region definition and mask settings are respected when reading the input map.

## <span id="see-also">SEE ALSO</span>

*[i.fft](i.fft.html), [i.ifft](i.ifft.html), [r.mapcalc](r.mapcalc.html), [r.mfilter](r.mfilter.html), [r.slope.aspect](r.slope.aspect.html)*

## <span id="author">AUTHOR</span>

David Satnik, GIS Laboratory, Central Washington University

## SOURCE CODE

Available at: [i.zc source code](https://github.com/OSGeo/grass/tree/main/imagery/i.zc) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.zc))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
