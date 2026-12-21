<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.slopeunits*** - Toolset for calculating metrics for slope units

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.slopeunits* is a GRASS GIS addon toolset that creates, cleans and calculate metrics for slope units. Additionally, optimal input values can be determined. The *r.slopeunits* toolset consists of currently four modules:

- [r.slopeunits.create](r.slopeunits.create.html): Creates a raster layer of slope units. Optionally, a vector map can be created.
- [r.slopeunits.clean](r.slopeunits.clean.html): Cleans slope units layer, e.g. results of r.slopeunits.create.
- [r.slopeunits.metrics](r.slopeunits.metrics.html): Creates metrics for slope units.
- [r.slopeunits.optimize](r.slopeunits.optimize.html): Determines optimal input values for slope units.

## <span id="references">REFERENCES</span>

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## <span id="authors">AUTHORS</span>

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (translation to python, refactoring), Carmen Tawalika (translation to python, refactoring), [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.slopeunits source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.slopeunits) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.slopeunits))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
