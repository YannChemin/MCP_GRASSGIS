<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***i.sentinel*** - Toolset for download and processing of Copernicus Sentinel products

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *i.sentinel* toolset consists of currently six modules:

[i.sentinel.coverage](i.sentinel.coverage.html)  
checks the area coverage of Sentinel-1 or Sentinel-2 scenes selected by filters

[i.sentinel.download](i.sentinel.download.html)  
downloads Copernicus Sentinel products from [Copernicus Open Access Hub](https://scihub.copernicus.eu/)

[i.sentinel.parallel.download](i.sentinel.parallel.download.html)  
downloads parellelized (using i.sentinel.download) Copernicus Sentinel products from [Copernicus Open Access Hub](https://scihub.copernicus.eu/)

[i.sentinel.import](i.sentinel.import.html)  
imports already downloaded Sentinel products into GRASS GIS mapset

[i.sentinel.preproc](i.sentinel.preproc.html)  
imports and performs atmospheric correction on Sentinel-2 images

[i.sentinel.mask](i.sentinel.mask.html)  
creates clouds and shadows masks for Sentinel-2 images

## <span id="requirements">REQUIREMENTS</span>

- [Sentinelsat library](https://pypi.org/project/sentinelsat/)
- [Pandas library](https://pypi.org/project/pandas/)

## <span id="authors">AUTHORS</span>

Martin Landa, [GeoForAll Lab](https://geomatics.fsv.cvut.cz/research/geoforall/), CTU in Prague, Czech Republic with support of [OpenGeoLabs](https://opengeolabs.cz/en/home/) company

Roberta Fagandini, GSoC 2018 student, Italy

Anika Weinmann, Guido Riembauer, Markus Neteler, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.sentinel) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.sentinel))

Latest change: Thursday Nov 26 15:45:05 2026 in commit: 1e97369e000dc440840433de4521306c73108600

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
