<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.rescale.eq*** - Rescales histogram equalized the range of category values in a raster map layer.

## KEYWORDS

[raster](raster.html), [rescale](topic_rescale.html)

## SYNOPSIS

<div id="name">

**r.rescale.eq**  

</div>

**r.rescale.eq --help**  

<div id="synopsis">

**r.rescale.eq** **input**=*name* \[**from**=*min,max*\] **output**=*name* **to**=*min,max* \[**title**=*phrase*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
The name of the raster map to be rescaled

**from**=*min,max*  
The input data range to be rescaled (default: full range of input map)

**output**=*name* **\[required\]**  
The resulting raster map name

**to**=*min,max* **\[required\]**  
The output data range

**title**=*phrase*  
Title for new raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.rescale.eq* program rescales the range of category values appearing in a raster map layer with equalized histogram. A new raster map layer, and an appropriate category file and color table based upon the original raster map layer, are generated with category labels that reflect the original category values that produced each category. This command is useful for producing representations with a reduced number of categories from a raster map layer with a large range of category values (e.g., elevation). *Rescaled* map layers are appropriate for use in such GRASS commands as *[r.stats](r.stats.html)*, *[r.report](r.report.html)*, and *[r.coin](r.coin.html)*.

## <span id="example">EXAMPLE</span>

To rescale an elevation raster map layer with category values ranging from 1090 meters to 1800 meters into the range 0-255, the following command line could be used (without the *from* parameter, the full value range will be used):

<div class="code">

    r.rescale.eq input=elevation from=1090,1800 output=elevation.255 to=0,255

</div>

## <span id="notes">NOTES</span>

Category values that fall beyond the input range will become NULL. This allows the user to select a subset of the full category value range for rescaling if desired. This also means that the user should know the category value range for the input raster map layer. The user can request the *r.rescale.eq* program to determine this range, or can obtain it using the *[r.describe](r.describe.html)* or *[r.info](r.info.html)* command. If the category value range is determined using *r.rescale.eq*, the input raster map layer is examined, and the minimum and maximum non-NULL category values are selected as the input range.

## <span id="see-also">SEE ALSO</span>

*[r.coin](r.coin.html), [r.describe](r.describe.html), [r.info](r.info.html), [r.mapcalc](r.mapcalc.html), [r.reclass](r.reclass.html), [r.rescale](r.rescale.html), [r.report](r.report.html), [r.resample](r.resample.html), [r.stats](r.stats.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.rescale.eq source code](https://github.com/OSGeo/grass/tree/main/raster/r.rescale.eq) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.rescale.eq))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
