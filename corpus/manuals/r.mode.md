<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mode*** - Finds the mode of values in a cover map within areas assigned the same category value in a user-specified base map.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [algebra](keywords.html#algebra)

## SYNOPSIS

<div id="name">

**r.mode**  

</div>

**r.mode --help**  

<div id="synopsis">

**r.mode** **base**=*string* **cover**=*string* **output**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**base**=*string* **\[required\]**  
Base map to be reclassified

**cover**=*string* **\[required\]**  
Coverage map

**output**=*string* **\[required\]**  
Output map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mode* calculates the most frequently occurring value (i. e., mode) of data contained in a *cover* raster map layer for areas assigned the same category value in the user-specified *base* raster map layer. These modes are stored in the new *output* map layer.

The *output* map is actually a *reclass* of the *base* map.

The **base** parameter defines an existing raster map layer in the user's current mapset search path. For each group of cells assigned the same category value in the *base* map, the mode of the values assigned these cells in the *cover* map will be computed.

The **cover** parameter defines an existing raster map layer containing the values to be used to compute the mode within each category of the *base* map.

## <span id="notes">NOTES</span>

The user should use the results of *r.mode* with care. Since this utility assigns a value to each cell which is based on global information (i.e., information at spatial locations other than just the location of the cell itself), the resultant map layer is only valid if the geographic region and mask settings are the same as they were at the time that the result map was created.

Results are affected by the current region settings and mask.

## <span id="example">EXAMPLE</span>

Mode of K-factor (erosion) for Spearfish fields:

<div class="code">

    g.region raster=fields -p
    r.mode base=fields cover=soils.Kfactor output=K.by.farm.mode
    r.univar K.by.farm.mode

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.category](r.category.html), [r.clump](r.clump.html), [r.describe](r.describe.html), [r.mapcalc](r.mapcalc.html), [r.mfilter](r.mfilter.html), [r.neighbors](r.neighbors.html), [r.reclass](r.reclass.html), [r.stats](r.stats.html), [r.statistics](r.statistics.html), [r.univar](r.univar.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.mode source code](https://github.com/OSGeo/grass/tree/main/raster/r.mode) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.mode))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
