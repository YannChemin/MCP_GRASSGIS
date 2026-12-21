<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.in.spotvgt*** - Imports SPOT VGT NDVI data into a raster map.

## KEYWORDS

[imagery](imagery.html), [import](topic_import.html), [NDVI](keywords.html#NDVI), [SPOT](keywords.html#SPOT)

## SYNOPSIS

<div id="name">

**i.in.spotvgt**  

</div>

**i.in.spotvgt --help**  

<div id="synopsis">

**i.in.spotvgt** \[-**a**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Also import quality map (SM status map layer) and filter NDVI map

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
Name of input SPOT VGT NDVI HDF file

**output**=*name*  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#export-of-entire-world-spot-vgt-maps" class="toc">Export of entire world SPOT VGT maps</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.in.spotvgt* imports SPOT Vegetation (1km, global) NDVI data sets. After import the digital numbers (DN) are remapped to VEGETATION NDVI values and the NDVI color table is applied. The imported DN map is removed after remapping.

Apparently missing raster cells due to bad pixel quality are reconstructed by the SPOT operating team in the NDVI file. The differences between the filtered (-a flag) and raw NDVI map should be compared.

## <span id="notes">NOTES</span>

The SPOT VGT files are delivered in HDF4 (Hierarchical Data Format Release 4) format. It is required to have the GDAL libraries installed with HDF4 support.

## <span id="example">EXAMPLE</span>

### <span id="export-of-entire-world-spot-vgt-maps">Export of entire world SPOT VGT maps</span>

When working with SPOT VGT with entire world extent, it is recommended to zoom to *w=180W* and *e=180E* instead of using the map extent for map export. These entire world SPOT VGT data are exceeding -180.0 degree which can lead to unhelpful large East-West coordinates in the exported file. It is also recommended to then use an export command which respects the user settings. Example:

<div class="code">

    # import:
    i.in.spotvgt 0001_NDV.HDF

    # export:
    g.region w=180W e=180E n=75:00:16.071429N s=56:00:16.069919S res=0:00:32.142857 -p
    r.out.gdal 0001_NDV format=GTiff out=spotndvi.tif

</div>

## <span id="see-also">SEE ALSO</span>

*[r.in.gdal](r.in.gdal.html), [r.out.gdal](r.out.gdal.html)*

## <span id="references">REFERENCES</span>

[SPOT Vegetation (1km, global) NDVI data set server](http://free.vgt.vito.be/)  
[SPOT Vegetation FAQ](http://www.vgt.vito.be/faqnew/index.html)  
[1.13 How must I read the 8 bits of the status map?](http://www.vgt.vito.be/faqnew/) - Quality map

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [i.in.spotvgt source code](https://github.com/OSGeo/grass/tree/main/scripts/i.in.spotvgt) ([history](https://github.com/OSGeo/grass/commits/main/scripts/i.in.spotvgt))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
