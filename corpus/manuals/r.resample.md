<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.resample*** - GRASS raster map layer data resampling capability.

## KEYWORDS

[raster](raster.html), [resample](topic_resample.html), [nearest neighbor](keywords.html#nearest%20neighbor)

## SYNOPSIS

<div id="name">

**r.resample**  

</div>

**r.resample --help**  

<div id="synopsis">

**r.resample** **input**=*string* **output**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of an input layer

**output**=*string* **\[required\]**  
Name of an output layer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.resample* resamples the data values in a user-specified raster input map layer *name* (bounded by the current geographic region and masked by the current mask), and produces a new raster output map layer *name* containing the results of the resampling. The category values in the new raster output map layer will be the same as those in the original, except that the resolution and extent of the new raster output map layer will match those of the current geographic region settings (see *[g.region](g.region.html)*). *r.resample* is intended for resampling of discrete raster data (such as land cover, geology or soil type) to a different resolution. Continuous data (such as elevation or temperature) usually require reinterpolation when changing resolution, see *[r.resamp.interp](r.resamp.interp.html)*.

## <span id="notes">NOTES</span>

The method by which resampling is conducted is "nearest neighbor" (see *[r.neighbors](r.neighbors.html)*). The resulting raster map layer will have the same resolution as the resolution of the current geographic region (set using *[g.region](g.region.html)*).

The resulting raster map layer may be identical to the original raster map layer. The *r.resample* program will copy the color table and history file associated with the original raster map layer for the resulting raster map layer and will create a modified category file which contains description of only those categories which appear in resampled file.

When the user resamples a GRASS *reclass* file, a true raster map is created by *r.resample*.

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.mapcalc](r.mapcalc.html), [r.mfilter](r.mfilter.html), [r.neighbors](r.neighbors.html), [r.rescale](r.rescale.html), [r.resamp.interp](r.resamp.interp.html)*

Overview: [Interpolation and Resampling](https://grasswiki.osgeo.org/wiki/Interpolation) in GRASS

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.resample source code](https://github.com/OSGeo/grass/tree/main/raster/r.resample) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.resample))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
