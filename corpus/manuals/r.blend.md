<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.blend*** - Blends color components of two raster maps by a given ratio.

## KEYWORDS

[raster](raster.html), [composite](topic_composite.html)

## SYNOPSIS

<div id="name">

**r.blend**  

</div>

**r.blend --help**  

<div id="synopsis">

**r.blend** \[-**c**\] **first**=*name* **second**=*name* **output**=*basename* \[**percent**=*float*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Combine resulting R,G,B layers into single output map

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

**first**=*name* **\[required\]**  
Name of first raster map for blending

**second**=*name* **\[required\]**  
Name of second raster map for blending

**output**=*basename* **\[required\]**  
Basename for red, green and blue output raster maps

**percent**=*float*  
Percentage weight of first map for color blending

Options: *0-100*

Default: *50*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.blend* blends color components of 2 raster maps by a specified percentage of the first map.

## <span id="example">EXAMPLE</span>

Blending the aspect map with the elevation map for a shaded map (North Carolina sample dataset):

<div class="code">

    g.region raster=elevation
    r.relief input=elevation output=relief zscale=10
    r.blend -c first=elevation second=relief output=blend percent=75

</div>

<div align="center" style="margin: 10px">

[<img src="r_blend.png" data-border="0" width="600" height="540" alt="r.blend example" />](r_blend.png)  
*Figure: Elevation blended with shaded relief*

</div>

## <span id="see-also">SEE ALSO</span>

*[d.shade](d.shade.html), [g.region](g.region.html), [r.shade](r.shade.html), [r.colors](r.colors.html), [r.his](r.his.html), [r.mapcalc](r.mapcalc.html), [r.rgb](r.rgb.html), [r.support](r.support.html)*

## <span id="authors">AUTHORS</span>

Unknown: probably CERL  
Updated to GRASS 5.7 by Michael Barton, Arizona State University

## SOURCE CODE

Available at: [r.blend source code](https://github.com/OSGeo/grass/tree/main/scripts/r.blend) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.blend))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
