# r.dop.import

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.dop.import`
> **Language**: make, python. Entry point: `r.dop.import/r.dop.import.py`.
> **Status**: local source; also in grass-addons (online).

Downloads and imports DOPs for specified federal state and AOI

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/keywords.html#raster), import](https://grass.osgeo.org/grass-stable/manuals/keywords.html#import), elevation](https://grass.osgeo.org/grass-stable/manuals/keywords.html#elevation)

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory
- `-r` Use native data resolution
- `-o` For local data import: if no matching local data found, try to access via open data portal
- `-n` For local data import: no federal state folder in local_data_dir needed (works only if not for another federal state data should be downloaded)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DOPs import to |
| federal_state |  | no | yes |  | Federal state(s) related to the area of interest, e.g.: "Nordrhein-Westfalen" |
| federal_state_file |  | no |  |  | Path to text file containing the federal state(s) related to the area of interest |
| local_data_dir |  | no |  |  | Directory with raster map of DOPs to import (e.g. VRT) |
| download_dir |  | no | no |  | Path of download folder |
| hist_year |  | no |  |  | Download historic data for given year (Note: Currently only supported for NW) |
| metadata | string | no | no |  | Path to metadata output file (markdown format) |

## Source map

- `lib_dop/r_dop_import_lib.py`: `setup_parallel_processing@62`, `rescale_to_1_255@80`, `create_grid_and_tiles_list@115`, `import_dop_from_wms@209`, `keep_data_nw@308`, `keep_data_bb_be@325`, `keep_data_sn@343`, `keep_data_ni@362`, `import_and_reproject@378`, `import_local_data@582`
- `lib_dop/r_dop_import_metadata_lib.py`: `get_download_urls_and_names@20`
- `r.dop.import.bb.be/r.dop.import.bb.be.py`: `cleanup@123`, `main@133`
- `r.dop.import.bw/r.dop.import.bw.py`: `cleanup@122`, `main@132`
- `r.dop.import.by/r.dop.import.by.py`: `cleanup@119`, `main@129`
- `r.dop.import.hb/r.dop.import.hb.py`: `cleanup@123`, `main@133`
- `r.dop.import.he/r.dop.import.he.py`: `cleanup@119`, `main@129`
- `r.dop.import.hh/r.dop.import.hh.py`: `cleanup@125`, `main@135`
- `r.dop.import.mv/r.dop.import.mv.py`: `cleanup@124`, `main@134`
- `r.dop.import.ni/r.dop.import.ni.py`: `cleanup@123`, `main@133`
- `r.dop.import.nw/r.dop.import.nw.py`: `cleanup@131`, `main@141`
- `r.dop.import.rp/r.dop.import.rp.py`: `cleanup@123`, `main@133`
- `r.dop.import.sh/r.dop.import.sh.py`: `cleanup@123`, `main@133`
- `r.dop.import.sl/r.dop.import.sl.py`: `cleanup@119`, `main@129`
- `r.dop.import.sn/r.dop.import.sn.py`: `cleanup@125`, `main@135`
- `r.dop.import.st/r.dop.import.st.py`: `cleanup@123`, `main@133`
- `r.dop.import.th/r.dop.import.th.py`: `cleanup@119`, `main@129`
- `r.dop.import.worker.bb.be/r.dop.import.worker.bb.be.py`: `cleanup@119`, `main@138`
- `r.dop.import.worker.bw/r.dop.import.worker.bw.py`: `cleanup@123`, `main@136`
- `r.dop.import.worker.by/r.dop.import.worker.by.py`: `cleanup@117`, `main@130`
- `r.dop.import.worker.hb/r.dop.import.worker.hb.py`: `cleanup@125`, `main@138`
- `r.dop.import.worker.he/r.dop.import.worker.he.py`: `cleanup@119`, `main@132`
- `r.dop.import.worker.hh/r.dop.import.worker.hh.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.mv/r.dop.import.worker.mv.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.ni/r.dop.import.worker.ni.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.nw/r.dop.import.worker.nw.py`: `cleanup@119`, `main@138`
- `r.dop.import.worker.rp/r.dop.import.worker.rp.py`: `cleanup@122`, `main@141`
- `r.dop.import.worker.sh/r.dop.import.worker.sh.py`: `cleanup@120`, `main@139`
- `r.dop.import.worker.sl/r.dop.import.worker.sl.py`: `cleanup@117`, `main@130`
- `r.dop.import.worker.sn/r.dop.import.worker.sn.py`: `cleanup@119`, `main@138`
- `r.dop.import.worker.st/r.dop.import.worker.st.py`: `cleanup@133`, `download_dop_st@158`, `main@224`
- `r.dop.import.worker.th/r.dop.import.worker.th.py`: `cleanup@118`, `main@131`
- `r.dop.import/r.dop.import.py`: `cleanup@161`, `get_addon_name@170`, `main@177`

## Documentation found in the project

<!-- source: r.dop.import.html -->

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

<!-- source: r.dop.import.md -->

<!-- markdownlint-disable MD041 -->

[![image-alt](https://github.com/OSGeo/grass/raw/main/man/grass_logo.png)](https://grass.osgeo.org/grass-stable/manuals/index.html)

______________________________________________________________________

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

| Federal state | fs | DOP Import Addon | Tile-index | Data Download | Resolution | Data Source |
| - | - | - | - | - | - | - |
| Baden-Württemberg | BW | &#9745; | (via WMS) | | 20cm | [Open GeoData Portal](https://opengeodata.lgl-bw.de/#/) |
| Bayern | BY | &#9745; | (via WMS) | | 20cm | [Open GeoData](https://geodaten.bayern.de/opengeodata/) |
| Berlin | BE | &#9745; | &#9745; | data download as .zip and .tif | 20cm | |
| Brandenburg | BB | &#9745; | &#9745; | data download as .zip and .tif | 20cm | |
| Bremen | HB | &#9745; | (via WMS) | | 10cm | [Geoportal](https://geoportal.bremen.de/geoportal/#) |
| Hamburg | HH | &#9745; | &#9745; | data download as .zip and .tif | 20cm | [Geoportal](https://geoportal-hamburg.de/) |
| Hessen | HE | &#9745; | (via WMS) | | 20cm | |
| Mecklenburg-Vorpommern | MV | &#9745; | &#9745; | data download as .tif | 20cm | [Downloadportal](https://laiv.geodaten-mv.de/afgvk/) |
| Niedersachsen | NI | &#9745; | &#9745; | data download as .tif | 20cm | |
| Nordrhein-Westfalen | NW | &#9745; | &#9745; | data download as .jp2 | 10cm | |
| Rheinland-Pfalz | RP | &#9745; | &#9745; (no automatic updating) | | 20cm | |
| Saarland | SL | &#9745; | (via WMS) | | 20cm | [Geoportal](https://geoportal.saarland.de/) |
| Sachsen | SN | &#9745; | &#9745; | data download as .zip and .tif plus .csv | 20cm | |
| Sachsen-Anhalt | ST | &#9745; | &#9745; | data download as .tif | 20cm | [Geodatenportal](https://www.lvermgeo.sachsen-anhalt.de/de/gdp-open-data.html) |
| Schleswig-Holstein | SH | &#9745; | &#9745; | data download as .tif | 20cm | [Downloadportal](https://geodaten.schleswig-holstein.de/gaialight-sh/_apps/dladownload/) |
| Thüringen | TH | &#9745; | (via WMS) | | 20cm | |

## REQUIREMENTS

[grass-gis-helpers\>=4.3.1](https://pypi.org/project/grass-gis-helpers/)

## SEE ALSO

*[r.dem.import](https://github.com/mundialis/r.dem.import) for import of digital elevation models*

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Julia Haas, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Victoria-Leandra Brunn, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

