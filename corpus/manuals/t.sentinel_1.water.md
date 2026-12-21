<div class="toc">

#### Table of contents

- <a href="#name" class="toc">NAME</a>
- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

<div id="container">

[![GRASS logo](grass_logo.png)](https://grass.osgeo.org/grass-stable/manuals/index.html)

------------------------------------------------------------------------

## <span id="name">NAME</span>

***t.sentinel_1.water*** - Toolset for detecting water areas in Copernicus Sentinel-1 GRD scenes and registration of the watermasks in a space time dataset.

## <span id="keywords">KEYWORDS</span>

[imagery](https://grass.osgeo.org/grass-stable/manuals/imagery.html), [import](https://grass.osgeo.org/grass-stable/manuals/topic_import.html), [satellite](keywords.html#satellite), [Sentinel](keywords.html#Sentinel)

## <span id="description">DESCRIPTION</span>

The *t.sentinel_1.water* toolset consists of currently four modules:

- [i.sentinel_1.water](i.sentinel_1.water.html): detects water areas in Sentinel-1 GRD scenes using automatic or manual thresholding and region growing. Water areas are corrected using a Height-Above-Nearest-Drainage (HAND) raster.
- [i.sentinel_1.water.worker](i.sentinel_1.water.worker.html): this is a worker Addon to run *i.sentinel_1.water* in parallel in a dedicated mapset.
- [r.water.validate](r.water.validate.html): compares the estimated watermap with a raster map reference.
- [t.sentinel_1.watermasks](t.sentinel_1.watermasks.html): detects water areas in Sentinel-1 GRD scenes using [i.sentinel_1.water](i.sentinel_1.water.html) and registers the watermasks in a space time dataset.

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [Toolset for detecting water areas in Copernicus Sentinel-1 GRD scenes source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/t.sentinel_1.water) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/t.sentinel_1.water))

Latest change: Friday Sep 11 11:03:37 2026 in commit: cace72565b69eadeaa6716f2f2f7d7393e64f669

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
