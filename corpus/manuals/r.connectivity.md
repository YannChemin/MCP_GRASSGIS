<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.connectivity*** - Toolset for conducting connectivity analysis of ecological networks

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.connectivity* is a toolset for conducting connectivity analysis of ecological networks. The toolset consists of three modules:

- [r.connectivity.distance](r.connectivity.distance.html)
- [r.connectivity.network](r.connectivity.network.html)
- [r.connectivity.corridors](r.connectivity.corridors.html)

All the modules of the r.connectivity toolset can be installed in GRASS as follows:

<div class="code">

    g.extension operation=add extension=r.connectivity

</div>

## <span id="notes">NOTES</span>

The tools require the following underlying libraries and software:  

- Cran R
- igraph and the igraph package for R
- ghostscript

## <span id="example">EXAMPLE</span>

An example for a full workflow is provided in the manual of the individual tools applied in the following order: [r.connectivity.distance](r.connectivity.distance.html), [r.connectivity.network](r.connectivity.network.html) [r.connectivity.corridors](r.connectivity.corridors.html)

## <span id="reference">REFERENCE</span>

**Framstad, E., Blumentrath, S., Erikstad, L. & Bakkestuen, V. 2012** (in Norwegian): Naturfaglig evaluering av norske verneområder. Verneområdenes funksjon som økologisk nettverk og toleranse for klimaendringer. NINA Rapport 888: 126 pp. Norsk institutt for naturforskning (NINA), Trondheim. <https://www.nina.no/archive/nina/PppBasePdf/rapport/2012/888.pdf>

## <span id="see-also">SEE ALSO</span>

*[r.connectivity.distance](r.connectivity.distance.html), [r.connectivity.network](r.connectivity.network.html) [r.connectivity.corridors](r.connectivity.corridors.html) [r.cost](https://grass.osgeo.org/grass-stable/manuals/r.cost.html) [v.distance](https://grass.osgeo.org/grass-stable/manuals/v.distance.html)*

## <span id="author">AUTHOR</span>

For authors, please refer to each module of r.connectivity.

## SOURCE CODE

Available at: [r.connectivity source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.connectivity) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.connectivity))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
