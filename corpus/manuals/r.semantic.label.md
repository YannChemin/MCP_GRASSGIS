<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.semantic.label*** - Manages semantic label information assigned to a single raster map or to a list of raster maps.

## KEYWORDS

[general](general.html), [imagery](topic_imagery.html), [semantic label](keywords.html#semantic%20label), [image collections](keywords.html#image%20collections)

## SYNOPSIS

<div id="name">

**r.semantic.label**  

</div>

**r.semantic.label --help**  

<div id="synopsis">

**r.semantic.label** **map**=*name*\[,*name*,...\] \[**semantic_label**=*name*\[,*name*,...\]\] **operation**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**map**=*name\[,*name*,...\]* **\[required\]**  
Name of raster map(s)

**semantic_label**=*name\[,*name*,...\]*  
Name of semantic label identifier (example: S2_1)

**operation**=*string* **\[required\]**  
Operation to be performed

Options: *add, remove, print*

Default: *add*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#assign-semantic-label-to-a-single-raster-map" class="toc">Assign semantic label to a single raster map</a>
  - <a href="#assign-semantic-label-to-a-list-of-raster-maps" class="toc">Assign semantic label to a list of raster maps</a>
  - <a href="#assign-different-semantic-labels-to-a-list-of-raster-maps" class="toc">Assign different semantic labels to a list of raster maps</a>
  - <a href="#remove-semantic-label-from-a-list-of-raster-maps" class="toc">Remove semantic label from a list of raster maps</a>
  - <a href="#print-semantic-label-information-about-single-raster-map" class="toc">Print semantic label information about single raster map</a>
  - <a href="#print-extended-semantic-label-information-for-a-list-of-raster-map" class="toc">Print extended semantic label information for a list of raster map</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.semantic.label* allows assigning a semantic label information to a single raster map or to a list of specified raster maps. Semantic label can be defined by **semantic_label** option. Already assigned semantic label can be removed from a specified raster map by **operation=remove**. The module also allows printing detailed semantic label information already assigned to a raster map by **operation=print**.

Either a single raster map or a list of raster maps can be given by **map** option.

## <span id="notes">NOTES</span>

Note that *only raster maps from the current mapsets* can be modified.

For more information about semantic label concept and supported sensors (generic multispectral system, Landsat-5, Landsat-7, Landsat-8, Sentinel-2) see the *[i.band.library](i.band.library.html)* module.

Semantic labels are supported by temporal GRASS modules. Name of STRDS can be extended by band identifier in order to filter the result by a semantic label. See *[t.register](t.register.html#support-for-semantic-labels)*, *[t.rast.list](t.rast.list.html#filtering-the-result-by-semantic-label)*, *[t.info](t.info.html#space-time-dataset-with-semantic-labels-assigned)* and *[t.rast.mapcalc](t.rast.mapcalc.html#semantic-label-filtering)* modules for examples.

## <span id="examples">EXAMPLES</span>

### <span id="assign-semantic-label-to-a-single-raster-map">Assign semantic label to a single raster map</span>

<div class="code">

    r.semantic.label map=T33UVR_20180506T100031_B01 semantic_label=S2_1

</div>

### <span id="assign-semantic-label-to-a-list-of-raster-maps">Assign semantic label to a list of raster maps</span>

<div class="code">

    r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180521T100029_B01 semantic_label=S2_1,S2_1

</div>

### <span id="assign-different-semantic-labels-to-a-list-of-raster-maps">Assign different semantic labels to a list of raster maps</span>

<div class="code">

    r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180506T100031_B02 semantic_label=S2_1,S2_2

</div>

### <span id="remove-semantic-label-from-a-list-of-raster-maps">Remove semantic label from a list of raster maps</span>

<div class="code">

    r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180506T100031_B02 operation=remove

</div>

### <span id="print-semantic-label-information-about-single-raster-map">Print semantic label information about single raster map</span>

<div class="code">

    r.semantic.label map=T33UVR_20180506T100031_B01 operation=print

</div>

### <span id="print-extended-semantic-label-information-for-a-list-of-raster-map">Print extended semantic label information for a list of raster map</span>

<div class="code">

    r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180506T100031_B02 operation=print

</div>

## <span id="known-issues">KNOWN ISSUES</span>

*r.semantic.label* allows managing semantic labels only related to 2D raster maps.

## <span id="see-also">SEE ALSO</span>

*[i.band.library](i.band.library.html), [r.info](r.info.html), [r.support](r.support.html)*

## <span id="authors">AUTHORS</span>

Martin Landa  
Development sponsored by [mundialis GmbH & Co. KG](https://www.mundialis.de/en) (for the [openEO](https://openeo.org) EU H2020 grant 776242)

## SOURCE CODE

Available at: [r.semantic.label source code](https://github.com/OSGeo/grass/tree/main/scripts/r.semantic.label) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.semantic.label))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
