<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.basins.fill*** - Generates watershed subbasins raster map.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [watershed](keywords.html#watershed)

## SYNOPSIS

<div id="name">

**r.basins.fill**  

</div>

**r.basins.fill --help**  

<div id="synopsis">

**r.basins.fill** **cnetwork**=*name* **tnetwork**=*name* **output**=*name* **number**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**cnetwork**=*name* **\[required\]**  
Name of input coded stream network raster map

**tnetwork**=*name* **\[required\]**  
Name of input thinned ridge network raster map

**output**=*name* **\[required\]**  
Name for output raster map

**number**=*integer* **\[required\]**  
Number of passes through the dataset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.basins.fill* generates a raster map layer depicting subbasins, based on input raster map layers for the coded stream network (where each channel segment has been "coded" with a unique category value) and for the ridges within a given watershed. The raster map layer depicting ridges should include the ridge which defines the perimeter of the watershed. The coded stream network can be generated as part of the *[r.watershed](r.watershed.html)* program, but the map layer of ridges will need to be created by hand (for example, through digitizing done in *[wxGUI vector digitizer](wxGUI.vdigit.html)*).

The resulting output raster map layer will code the subbasins with category values matching those of the channel segments passing through them. A user-supplied number of passes through the data is made in an attempt to fill in these subbasins. If the resulting map layer from this program appears to have holes within a subbasin, the program should be rerun with a higher number of passes.

## <span id="notes">NOTES</span>

The current geographic region setting is ignored. Instead, the geographic region for the entire input stream's map layer is used.

## <span id="see-also">SEE ALSO</span>

See Appendix A of the **GRASS** [Tutorial: r.watershed](https://grass.osgeo.org/gdp/raster/r.watershed.ps) for further details on the combined use of *r.basins.fill* and *r.watershed*.

*[r.water.outlet](r.water.outlet.html), [r.watershed](r.watershed.html), [wxGUI vector digitizer](wxGUI.vdigit.html)*

## <span id="authors">AUTHORS</span>

Dale White, Dept. of Geography, Pennsylvania State University  
Larry Band, Dept. of Geography, University of Toronto, Canada

## SOURCE CODE

Available at: [r.basins.fill source code](https://github.com/OSGeo/grass/tree/main/raster/r.basins.fill) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.basins.fill))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
