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

***t.sentinel*** - Toolset for download and processing time series of Copernicus Sentinel products. This toolset is an addition to the [i.sentinel](https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.html) toolset.

## <span id="keywords">KEYWORDS</span>

[imagery](https://grass.osgeo.org/grass-stable/manuals/raster.html), [import](https://grass.osgeo.org/grass-stable/manuals/topic_import.html), [satellite](keywords.html#satellite), [Sentinel](keywords.html#Sentinel)

## <span id="description">DESCRIPTION</span>

The *t.sentinel* toolset consists of currently four modules.

*Helper modules:*

[i.sentinel.import.worker](i.sentinel.import.worker.html)  
imports Sentinel-2 data into a new mapset, and optionally resamples bands to 10m, usually called by **t.sentinel.import**

[i.sentinel.mask.worker](i.sentinel.mask.worker.html)  
runs **i.sentinel.mask** as a worker in different mapsets, usually called by **t.sentinel.mask**

*Processing modules:*

[t.sentinel.import](t.sentinel.import.html)  
downloads and imports multiple Sentinel-2 scenes in parallel and creates a STRDS

[t.sentinel.mask](t.sentinel.mask.html)  
creates a space time raster data set of cloud masks and shadow masks by running **i.sentinel.mask** parallelized

## <span id="requirements">REQUIREMENTS</span>

- [psutil library](https://pypi.python.org/pypi/psutil)

## <span id="authors">AUTHORS</span>

Anika Weinmann and Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [Toolset for download and processing time series of Sentinel products source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/t.sentinel) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/t.sentinel))

Latest change: Friday Sep 11 19:09:53 2026 in commit: 7852d5deeb223b1bd7848d32d0111894079baf2a

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
