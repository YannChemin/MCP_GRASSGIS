<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.geoglam*** - Lists and downloads GEOGLAM Crop Monitor raster maps from the GEOGLAM ArcGIS WMTS tile service.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [OGC web services](keywords.html#OGC%20web%20services), [OGC WMTS](keywords.html#OGC%20WMTS), [crop monitor](keywords.html#crop%20monitor), [GEOGLAM](keywords.html#GEOGLAM)

## SYNOPSIS

<div id="name">

**r.in.geoglam**  

</div>

**r.in.geoglam --help**  

<div id="synopsis">

**r.in.geoglam** \[-**lw**\] \[**crop**=*string*\] \[**year**=*integer*\] \[**month**=*integer*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List available crop/year/month datasets and exit

**-w**  
Download the whole extent of the dataset instead of the current computational region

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

**crop**=*string*  
Crop or synthesis product to download

Options: *Maize, Millet, Rice, Sorghum, Soybean, Synthesis, Wheat*

**year**=*integer*  
Year of the crop condition report

**month**=*integer*  
Month of the crop condition report

Options: *1-12*

**output**=*name*  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#list-available-datasets" class="toc">List available datasets</a>
  - <a href="#download-wheat-conditions-for-a-region" class="toc">Download wheat conditions for a region</a>
  - <a href="#download-the-global-synthesis-product" class="toc">Download the global synthesis product</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.geoglam* lists and downloads raster maps published by the [GEOGLAM Crop Monitor](https://cropmonitor.org/) (AMIS and Early Warning) ArcGIS tile server. The server publishes one map service per crop (or the multi-crop *Synthesis* product) and per monthly report, each available as an [OGC WMTS](https://www.ogc.org/publications/standard/wmts/) tile layer. Internally *r.in.geoglam* reuses *[r.in.wms](r.in.wms.html)* (driver **WMTS_GRASS**) to fetch and reproject the RGB tiles.

The tile server only serves pre-rendered cartography (a handful of fixed legend colours), not the underlying condition codes. *r.in.geoglam* therefore reads the service's own ArcGIS legend (crop condition class names and their exact swatch colours), classifies every pixel to the nearest legend colour with *r.mapcalc*, and discards the intermediate RGB bands. The output is a single categorical (CELL) raster with GEOGLAM category labels (*r.category*) and the original legend colours (*r.colors*) attached directly to the map — not the raw imagery.

Use the **-l** flag to list all crop/year/month combinations currently published by the server:

<div class="code">

    r.in.geoglam -l

</div>

To download a dataset, set **crop**, **year**, **month** and **output**. By default the data is clipped to the current computational region:

<div class="code">

    g.region n=40 s=30 e=40 w=20 res=0:06
    r.in.geoglam crop=Synthesis year=2023 month=10 output=synthesis_2023_10

</div>

Use the **-w** flag to instead download the whole extent of the dataset (the current computational region is left untouched):

<div class="code">

    r.in.geoglam -w crop=Maize year=2026 month=06 output=maize_2026_06_world

</div>

## <span id="notes">NOTES</span>

Category codes are fixed across all datasets, in decreasing order of severity, regardless of the order the server's legend happens to list them in:

<div class="code">

    1  Exceptional
    2  Favourable
    3  Watch
    4  Poor
    5  Failure
    6  Out of Season
    7  No Data

</div>

Not every dataset uses every class (for example the *Synthesis* product has no *Failure* class, which only applies to Early Warning countries); only the classes actually present in a given service's legend are attached to its output raster.

Classification is a nearest-legend-colour match per pixel; a small number of anti-aliased boundary pixels between adjacent country polygons may be assigned to a neighbouring class. Pixels outside any rendered country polygon (ocean, no data tile) are NULL.

The list of available crop/year/month combinations, and each dataset's legend, are retrieved live from the server, so newly published reports (or legend changes) become available to *r.in.geoglam* without any change to the module.

## <span id="requirements">REQUIREMENTS</span>

*r.in.geoglam* requires *r.in.wms* and the [gdalwarp](https://gdal.org/en/stable/programs/gdalwarp.html) and [gdaltransform](https://gdal.org/en/stable/programs/gdaltransform.html) utilities from the GDAL/OGR library.

## <span id="examples">EXAMPLES</span>

### <span id="list-available-datasets">List available datasets</span>

<div class="code">

    r.in.geoglam -l

</div>

### <span id="download-wheat-conditions-for-a-region">Download wheat conditions for a region</span>

<div class="code">

    g.region n=55 s=45 e=40 w=20 res=0:06
    r.in.geoglam crop=Wheat year=2022 month=10 output=wheat_2022_10

</div>

### <span id="download-the-global-synthesis-product">Download the global synthesis product</span>

<div class="code">

    r.in.geoglam -w crop=Synthesis year=2023 month=10 output=synthesis_2023_10_world

</div>

## <span id="see-also">SEE ALSO</span>

*[r.in.wms](r.in.wms.html), [r.category](r.category.html), [r.colors](r.colors.html), [r.mapcalc](r.mapcalc.html)*

- [GEOGLAM Crop Monitor](https://cropmonitor.org/)
- [OGC WMTS](https://www.ogc.org/publications/standard/wmts/)

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [r.in.geoglam source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.geoglam) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.geoglam))

Latest change: Friday Jul 24 09:49:58 2026 in commit: 2669310a5afe61176b23c9820a1d5265da9a7e67

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
