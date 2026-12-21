<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.dop.import*** - GRASS Reference Manual

<div class="toc">

#### Table of contents

- <a href="#name" class="toc">NAME</a>
- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#modules-in-this-toolset" class="toc">Modules in this toolset</a>
  - <a href="#overview-of-the%0Aavailable-digital-orthophotos" class="toc">Overview of the available digital orthophotos</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

[![image-alt](https://github.com/OSGeo/grass/raw/main/man/grass_logo.png)](https://grass.osgeo.org/grass-stable/manuals/index.html)

## NAME

***r.dop.import*** - Toolset for the import of digital orthophotos (DOPs). It includes import addons for the open geodata digital orthophotos for Germany and downloads digital orthophotos for a specified area of interest (AOI) and multiple federal states of Germany.

## KEYWORDS

[raster](https://grass.osgeo.org/grass-stable/manuals/keywords.html#raster), [import](https://grass.osgeo.org/grass-stable/manuals/keywords.html#import), [elevation](https://grass.osgeo.org/grass-stable/manuals/keywords.html#elevation)

## DESCRIPTION

### Modules in this toolset

- [r.dop.import](r.dop.import/README.md): downloads digital orthophotos (DOPs) for specified federal state and area of interest, and creates a single file of all downloaded digital orthophotos (DOPs).
- r.dop.import.{fs}: prepares the parallel download of digital orthophotos (DOPs) for the respective federal state in the selected AOI
- r.dop.import.worker.{fs}: downloads a single digital orthophoto (DOP) passed by r.dop.import.{fs}

### Overview of the available digital orthophotos

| Federal state          | fs  | DOP Import Addon | Tile-index                | Data Download                            | Resolution | Data Source                                                                              |
|------------------------|-----|------------------|---------------------------|------------------------------------------|------------|------------------------------------------------------------------------------------------|
| Baden-Württemberg      | BW  | ☑                | (via WMS)                 |                                          | 20cm       | [Open GeoData Portal](https://opengeodata.lgl-bw.de/#/)                                  |
| Bayern                 | BY  | ☑                | (via WMS)                 |                                          | 20cm       | [Open GeoData](https://geodaten.bayern.de/opengeodata/)                                  |
| Berlin                 | BE  | ☑                | ☑                         | data download as .zip and .tif           | 20cm       |                                                                                          |
| Brandenburg            | BB  | ☑                | ☑                         | data download as .zip and .tif           | 20cm       |                                                                                          |
| Bremen                 | HB  | ☑                | (via WMS)                 |                                          | 10cm       | [Geoportal](https://geoportal.bremen.de/geoportal/#)                                     |
| Hamburg                | HH  | ☑                | ☑                         | data download as .zip and .tif           | 20cm       | [Geoportal](https://geoportal-hamburg.de/)                                               |
| Hessen                 | HE  | ☑                | (via WMS)                 |                                          | 20cm       |                                                                                          |
| Mecklenburg-Vorpommern | MV  | ☑                | ☑                         | data download as .tif                    | 20cm       | [Downloadportal](https://laiv.geodaten-mv.de/afgvk/)                                     |
| Niedersachsen          | NI  | ☑                | ☑                         | data download as .tif                    | 20cm       |                                                                                          |
| Nordrhein-Westfalen    | NW  | ☑                | ☑                         | data download as .jp2                    | 10cm       |                                                                                          |
| Rheinland-Pfalz        | RP  | ☑                | ☑ (no automatic updating) |                                          | 20cm       |                                                                                          |
| Saarland               | SL  | ☑                | (via WMS)                 |                                          | 20cm       | [Geoportal](https://geoportal.saarland.de/)                                              |
| Sachsen                | SN  | ☑                | ☑                         | data download as .zip and .tif plus .csv | 20cm       |                                                                                          |
| Sachsen-Anhalt         | ST  | ☑                | ☑                         | data download as .tif                    | 20cm       | [Geodatenportal](https://www.lvermgeo.sachsen-anhalt.de/de/gdp-open-data.html)           |
| Schleswig-Holstein     | SH  | ☑                | ☑                         | data download as .tif                    | 20cm       | [Downloadportal](https://geodaten.schleswig-holstein.de/gaialight-sh/_apps/dladownload/) |
| Thüringen              | TH  | ☑                | (via WMS)                 |                                          | 20cm       |                                                                                          |

## REQUIREMENTS

[grass-gis-helpers\>=4.3.1](https://pypi.org/project/grass-gis-helpers/)

## SEE ALSO

*[r.dem.import](https://github.com/mundialis/r.dem.import) for import of digital elevation models*

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Julia Haas, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Victoria-Leandra Brunn, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.dop.import source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.dop.import) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.dop.import))

Latest change: Tuesday Nov 03 13:52:24 2026 in commit: 2bfe10c4c2d0aa1606fdaa9491423bf4886ffb31

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
