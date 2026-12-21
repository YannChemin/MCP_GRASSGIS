<div class="toc">

#### Table of contents

- <a href="#name" class="toc">NAME</a>
- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

<div id="container">

[![GRASS logo](grass_logo.png)](https://grass.osgeo.org/grass-stable/manuals/index.html)

------------------------------------------------------------------------

## <span id="name">NAME</span>

***i.sentinel_1*** is a GRASS GIS addon toolset that searches, downloads, imports and preprocesses SAR data from the [Alaska Satellite Facility](https://asf.alaska.edu/) using ESA's [SNAP](https://step.esa.int/main/download/snap-download/) software. If a region is covered by multiple Sentinel-1 GRD tiles, a mosaic can be created. Additionally, a forest extraction tool is included.

## <span id="keywords">KEYWORDS</span>

[imagery](https://grass.osgeo.org/grass-stable/manuals/raster.html), [import](https://grass.osgeo.org/grass-stable/manuals/topic_import.html), [satellite](keywords.html#satellite), [Sentinel](keywords.html#Sentinel)

## <span id="description">DESCRIPTION</span>

The *i.sentinel_1* toolset consists of currently five modules:

[i.sentinel_1.download_asf](i.sentinel_1.download_asf.html)  
searches and downloads SAR data from the [Alaska Satellite Facility](https://asf.alaska.edu/)

[i.sentinel_1.import](i.sentinel_1.import)  
preprocesses and imports Sentinel-1 GRD SAR data using ESA's [SNAP](https://step.esa.int/main/download/snap-download/) software

[i.sentinel_1.mosaic](i.sentinel_1.mosaic.html)  
downloads and imports an entire Sentinel-1 GRD SAR coverage for the current region using [i.sentinel_1.download_asf](i.sentinel_1.download_asf.html.html) and [i.sentinel_1.import](i.sentinel_1.import)

[i.sentinel_1.change](i.sentinel_1.change.html)  
extracts areas of change from two Sentinel-1 GRD SAR data time-steps using a user-defined change threshold of backscatter ratio

[i.sentinel_1.forest.mask](i.sentinel_1.forest.mask.html)  
extracts forest areas based on Sentinel-1 gamma0 VV and VH data using a rule-based image segmentation approach

## <span id="requirements">REQUIREMENTS</span>

Downloading ([i.sentinel_1.download_asf](i.sentinel_1.download_asf.html)):

- [aria2](https://aria2.github.io/)
- [NASA Earthdata](https://urs.earthdata.nasa.gov/) credentials

Preprocessing & importing ([i.sentinel_1.import](i.sentinel_1.import.html)):

- ESA's [SNAP](https://step.esa.int/main/download/snap-download/)
- SNAP-Python (snappy) interface needs to be configured ([instruction](https://senbox.atlassian.net/wiki/spaces/SNAP/pages/50855941/Configure+Python+to+use+the+SNAP-Python+snappy+interface))

Mosaicking ([i.sentinel_1.mosaic](i.sentinel_1.mosaic.html)):

- All of the above
- [i.sentinel.download](i.sentinel.download.html)
- [i.sentinel.import](i.sentinel.import.html)

Forest Extraction ([i.sentinel_1.forest.mask](i.sentinel_1.forest.mask.html)):

- [grass-gis-helpers](https://github.com/mundialis/grass-gis-helpers/)

## <span id="authors">AUTHORS</span>

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Hajar Benelcadi, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  

## SOURCE CODE

Available at: [Toolset for download and processing time series of Sentinel-1 products source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/i.sentinel_1) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/i.sentinel_1))

Latest change: Friday Sep 11 09:50:16 2026 in commit: 6b846e1cc72642be1c7e23047da1e9291b69913a

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
