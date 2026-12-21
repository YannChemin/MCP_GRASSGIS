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

***r.incora*** - Toolset for Incora landcover classification.

## <span id="keywords">KEYWORDS</span>

[raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), [classification](https://grass.osgeo.org/grass-stable/manuals/topic_classification.html)

## <span id="description">DESCRIPTION</span>

The *r.incora* toolset consists of currently three modules.

*Processing modules:*

[v.incora.training_data](v.incora.training_data.html)  
creates a vector map containing training points from a set of rules containing the output classes: forest, low vegetation, water, built-up, bare soil and agriculture.

[r.incora.postproc](r.incora.postproc.html)  
uses post processing to deal with mixed pixels identified in [v.incora.training_data](v.incora.training_data). Mixed pixels (class 70) are removed from the map. The gaps are then filled using [r.grow.distance](https://grass.osgeo.org/grass-stable/manuals/r.grow.distance.html).

[r.incora.change](r.incora.change.html)  
runs a change detection based on two input maps. The nomenclature is optimized for the incora project.

## <span id="requirements">REQUIREMENTS</span>

The following GRASS GIS Addons are required:

- [r.sample.category](https://grass.osgeo.org/grass-stable/manuals/addons/r.sample.category.html)
- [r.change.stats](https://github.com/mundialis/r.change.stats.html)
- [r.change.info](https://grass.osgeo.org/grass-stable/manuals/addons/r.change.info.html)

## <span id="authors">AUTHORS</span>

Anika Weinmann and Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [Toolset for Incora landcover classification source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.incora) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.incora))

Latest change: Thursday Sep 10 15:05:50 2026 in commit: 9c72d268ff5fd3060e8a5384ba37d3e3dcc30e8f

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
