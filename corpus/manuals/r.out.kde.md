<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.kde*** - Exports raster with variable transparency into an image file

## KEYWORDS

[raster](raster.html), [kernel density](topic_kernel_density.html), [visualization](keywords.html#visualization), [transparency](keywords.html#transparency), [heatmap](keywords.html#heatmap)

## SYNOPSIS

<div id="name">

**r.out.kde**  

</div>

**r.out.kde --help**  

<div id="synopsis">

**r.out.kde** **input**=*name* **background**=*name* **output**=*name* \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Raster map to be rendered with semi-transparency

**background**=*name* **\[required\]**  
Background raster map

**output**=*name* **\[required\]**  
Rendered output file

**method**=*string*  
Method to scale transparency

Options: *linear, logistic*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.kde* creates an image file (e.g., PNG, JPG, or GIF) where the **input** raster is rendered on top of **background** raster with varying transparency based on the values of the **input** raster. This can be used for example for visualization of kernel density estimate (KDE).

With logistic **method**, values are scaled so that lower values are more transparent and higher values are more opaque than with linear scaling.

This module requires [Python Imaging Library](https://pillow.readthedocs.io/en/stable/) (already required for GRASS GIS).

## <span id="example">EXAMPLE</span>

In this example, we visualize KDE of schools on top of shaded relief map.

<div class="code">

    g.region raster=elevation
    # create background map
    r.relief input=elevation output=relief
    # compute kernel density estimate
    v.kernel input=schools_wake output=schools_density radius=4000 multiplier=1000000
    r.colors map=schools_density color=bcyr
    r.out.kde input=schools_density background=relief method=logistic output=output.png

</div>

<img src="r_out_kde.png" data-border="0" />  

## <span id="see-also">SEE ALSO</span>

*[d.rast](https://grass.osgeo.org/grass-stable/manuals/d.rast.html), [v.kernel](https://grass.osgeo.org/grass-stable/manuals/v.kernel.html)*  
  
[Logistic function](https://en.wikipedia.org/wiki/Logistic_function)

## <span id="author">AUTHOR</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.out.kde source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.out.kde) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.out.kde))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
