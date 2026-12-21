<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***i.landsat*** - Toolset for downloading and importing of Landsat products

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *i.landsat* toolset consists of three modules:

[i.landsat.download](i.landsat.download.html)  
downloads Landsat TM, ETM and OLI data from [EarthExplorer](https://earthexplorer.usgs.gov/) using [landsatxplore](https://github.com/yannforget/landsatxplore) Python library

[i.landsat.import](i.landsat.import.html)  
imports Landsat data downloaded from EarthExplorer into GRASS GIS mapsets

[i.landsat.qa](i.landsat.qa.html)  
reclassifies Landsat QA band according to acceptable pixel quality as defined by the user

## <span id="requirements">REQUIREMENTS</span>

- An [EarthExplorer](https://ers.cr.usgs.gov/register) account
- [landsatxplore library](https://github.com/yannforget/landsatxplore) (install with `pip install landsatxplore`)

## <span id="authors">AUTHORS</span>

<a href="https://veroandreo.gitlab.io/" target="_blank">Veronica Andreo</a>, CONICET, Argentina.  
Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo (Norway)

## SOURCE CODE

Available at: [i.landsat source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.landsat) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.landsat))

Latest change: Tuesday Nov 10 19:11:07 2026 in commit: f75f0c4250ee2a7e77e397d024e47beed767f48b

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
