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

*i.sentinel_2* is a GRASS GIS addon toolset that searches, downloads, imports and preprocesses multi-spectral Sentinel-2 satellite data from the [ESA Copernicus mission](https://www.esa.int/Applications/Observing_the_Earth/Copernicus).

## <span id="keywords">KEYWORDS</span>

[imagery](https://grass.osgeo.org/grass-stable/manuals/imagery.html), [import](https://grass.osgeo.org/grass-stable/manuals/topic_import.html), [satellite](keywords.html#satellite), [Sentinel](keywords.html#Sentinel)

## <span id="description">DESCRIPTION</span>

The *i.sentinel_2* toolset consists of currently four modules:

- [i.sentinel_2.autotraining](i.sentinel_2.autotraining.html): Automatically generates training data from spectral indices and a reference classification and treecover map
- [i.sentinel_2.parallel.index](i.sentinel_2.parallel.index.html): calculates different indices in parallel
- [i.sentinel_2.sen2cor](i.sentinel_2.sen2cor.html): runs atmospheric correction on a single Sentinel-2 L1C scene using sen2cor
- [i.sentinel_2.ndvidiff](i.sentinel_2.ndvidiff.html): Calculates NDVI difference maps from Sentinel-2 L2A data

## <span id="requirements">REQUIREMENTS</span>

- *i.sentinel_2.sen2cor*: see [i.sentinel_2.sen2cor](i.sentinel_2.sen2cor.html) manual page

## <span id="authors">AUTHORS</span>

Guido Riembauer [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [Toolset for download and processing of Sentinel products source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/i.sentinel_2) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/i.sentinel_2))

Latest change: Tuesday Sep 15 15:26:32 2026 in commit: 041ac26bbc0d5c9d8a15a726da81c512f05545ae

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
