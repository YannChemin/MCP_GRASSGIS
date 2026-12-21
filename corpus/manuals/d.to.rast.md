<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.to.rast*** - Saves the contents of the active display monitor to a raster map.

## KEYWORDS

[display](display.html), [export](topic_export.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**d.to.rast**  

</div>

**d.to.rast --help**  

<div id="synopsis">

**d.to.rast** **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.to.rast* saves the content of the currently selected monitor into a raster map. The active monitor can be selected with *d.mon*. *d.to.rast* can be run from GUI Console tab, too. This module is not sensitive to computational region settings.

## <span id="example">EXAMPLE</span>

We combine different raster and vector map layers to create a composite layer which can be draped over elevation in 3D view. First, we add a couple of maps to layer manager:

<div class="code">

    g.region raster=elevation
    d.rast map=elevation
    d.rast map=lakes
    d.vect map=roadsmajor width=4
    d.vect map=roadsmajor width=2 color=yellow

    # create a raster map from the display
    d.to.rast output=composite

</div>

Then uncheck all layers except for elevation and switch to 3D view. In Data tab, set color map to the newly created composite map.

![](d_to_rast_3D_example.jpg)

Figure: Raster map created by *d.to.rast* draped over digital elevation model.

## <span id="see-also">SEE ALSO</span>

*[d.out.file](d.out.file.html), [d.erase](d.erase.html), [d.rast](d.rast.html), [d.vect](d.vect.html), [d.mon](d.mon.html)*

## <span id="author">AUTHOR</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [d.to.rast source code](https://github.com/OSGeo/grass/tree/main/scripts/d.to.rast) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.to.rast))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
