<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***t.stac*** - Toolset for working with SpatioTemporal Asset Catalogs

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#modules" class="toc">MODULES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *t.stac* toolset allows the user to explore metadata and ingest SpatioTemporal Asset Catalog (STAC) items, collections, and catalogs. The toolset is based on the PySTAC library and provides a set of modules for working with STAC APIs. [STAC](https://stacspec.org/) is a specification for organizing geospatial information in a way that is interoperable across software and data services. The [pystac-client](https://github.com/stac-utils/pystac-client) is used to interact with STAC APIs.

*t.stac.catalog* *t.stac.collection* *t.stac.item* *(WIP) t.stac.export*

## <span id="requirements">REQUIREMENTS</span>

- [pystac (\>=1.12)](https://pystac.readthedocs.io/en/stable/installation.html)
- [pystac_client (\>=0.8)](https://pystac-client.readthedocs.io/en/stable/)
- [tqdm (\>=4.67)](https://pypi.org/project/tqdm/)

After dependencies are fulfilled, the toolset can be installed using the *g.extension* tool:

<div class="code">

    g.extension extension=t.stac

</div>

## <span id="modules">MODULES</span>

*[t.stac.catalog.html](t.stac.catalog.html) [t.stac.collection.html](t.stac.collection.html) [t.stac.item.html](t.stac.item.html)*

## <span id="author">AUTHOR</span>

Corey White This work was funded by [OpenPlains Inc.](https://openplains.com/) and the [Center for Geospatial Analytics](https://cnr.ncsu.edu/geospatial/) at North Carolina State University.

## SOURCE CODE

Available at: [t.stac source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.stac) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.stac))

Latest change: Friday Aug 28 04:49:00 2026 in commit: 9641d81be273380ba3fcd7a38e1919a4841c56d3

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
