<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.category.trim*** - Export categories and corresponding colors as QGIS color file or csv file. Non-existing categories and their color definitions will be removed.

## KEYWORDS

[raster](raster.html), [color](topic_color.html), [color table](keywords.html#color%20table), [category](keywords.html#category)

## SYNOPSIS

<div id="name">

**r.category.trim**  

</div>

**r.category.trim --help**  

<div id="synopsis">

**r.category.trim** \[-**n**\] **input**=*name* \[**output**=*name*\] \[**csv**=*name*\] \[**qgis**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Recode layer to get consecutive category values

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
input map

**output**=*name*  
output map

**csv**=*name*  
Attribute table (csv format)

**qgis**=*name*  
QGIS color file (txt format)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#trim-redundant-category-labels-and-colors" class="toc">Trim redundant category labels and colors</a>
  - <a href="#recode-to-consecutive-category-values" class="toc">Recode to consecutive category values</a>
  - <a href="#export-qgis-color-map-file" class="toc">Export QGIS color map file</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">Examples</a>
- <a href="#see-also" class="toc">See also</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

### <span id="trim-redundant-category-labels-and-colors">Trim redundant category labels and colors</span>

In GRASS you can 'cut out' a subset of a larger raster layer by setting the extent to something smaller than the extent of the original map using g.region and/or by setting a mask using r.mask, after which you simply run r.mapcalc "newmap = oldmap".

You may have noticed that when creating the new map, all category labels and colour table of the original map are copied over to the new map, even for category values that are not in the new map. If you are working with categorical maps, this may not be what you want. See <a href="https://pvanb.wordpress.com/2015/09/22/categorical-maps-and-legends/" target="_blank">here</a> for a more detailed discussion.

With this addon you can trim the category and colour tables so it only contains category labels and colour definitions for the values present in the new map. You can do this on the input map, or do this on a copy of the map.

### <span id="recode-to-consecutive-category-values">Recode to consecutive category values</span>

If you prefer the map to have consecutive values (i.e., without gaps), there is the option to change the category values to a consecutive series by setting the n-flag. For example, if the map has the following categories values and labels (after the redundant category labels have been removed):

<div class="code">

    2 label2
    5 label5
    9 label9

</div>

Then the new recoded layer will have the category values and labels:

<div class="code">

    1 label2
    2 label5
    3 label9

</div>

### <span id="export-qgis-color-map-file">Export QGIS color map file</span>

The addon let's you export the categories, category labels and colours as QGIS colour map file. This is just a simple text file with the raster categories and corresponding colour definitions and category labels. QGIS can use this to set the colour and labels for a raster layer. See <a href="https://pvanb.wordpress.com/2015/09/22/categorical-maps-and-legends/" target="_blank">this blogpost</a> for more details how to use the colour map file in QGIS. Alternatively, you can also export the categories and category labels as a normal comma separated values (CSV) file, which can be easily viewed in a spreadsheet program such as Libre/Open Office Calc, Microsoft Excel, or Google Docs and can be easily shared together with an exported raster file for users that use other GIS programs.

## <span id="note">NOTE</span>

The file is only useful for categorical maps. Therefore only integer maps are accepted as input. To export color maps for continuous raster layers (or as an alternative to this plugin), have a look at the r.colors.out_sld plugin. To get QGIS color files, you need a two-step approach: (1) create a sld file using the r.colors.out_sld plugin, and (2) in QGIS, use the SLD4raster plugin to convert this to a qml file.

When you use the option to recode the map, you need to set an output map as well. It uses the *[r.recode](https://grass.osgeo.org/grass-stable/manuals/r.recode.html)* function, with the 'a' flag set, i.e., the region is aligned to the input raster map.

## <span id="examples">Examples</span>

See [here](https://pvanb.wordpress.com/grass-gis-categorical-raster-layers-in-qgis) for examples

## <span id="see-also">See also</span>

*[r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html), [r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [r.recode](https://grass.osgeo.org/grass-stable/manuals/r.recode.html) [r.colors.out_sld](r.colors.out_sld.html)*

## <span id="author">AUTHOR</span>

Paulo van Breugel, paulo at ecodiv.earth

## SOURCE CODE

Available at: [r.category.trim source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.category.trim) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.category.trim))

Latest change: Sunday Aug 02 19:46:35 2026 in commit: ea377a4caad4d2977a0a9aa77a24fa5d7d0f98aa

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
