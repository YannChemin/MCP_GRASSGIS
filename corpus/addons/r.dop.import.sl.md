# r.dop.import.sl

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.sl`
> **Language**: make, python. Entry point: `r.dop.import.sl.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Saarland and AOI.

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory
- `-r` Use native data resolution

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| download_dir |  | no | no |  | Path to download folder |
| nprocs | integer | no | no | -2 | Number of cores for multiprocessing, -2 is the number of available cores - 1 |
| metadata_file | string | no |  |  | Temporary file for metadata URLs |

## Source map

- `r.dop.import.sl.py`: `cleanup@119`, `main@129`

## Documentation found in the project

<!-- source: r.dop.import.sl.html -->

## DESCRIPTION

*r.dop.import.sl* downloads and imports [digital orthophotos (DOP)](https://geoportal.saarland.de/app-article/geobasisdatenuebersicht/) for Saarland (SL) and area of interest using the respective [WMS](https://geoportal.saarland.de/freewms/dop2025?).  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland - Namensnennung - Version 2.0,  
url: <https://www.govdata.de/dl-de/by-2-0>,  
source: (c) GeoBasis DE/LVGL-SL (2026) ([Landesamt für Vermessung, Geoinformation und Landentwicklung Saarland](https://geoportal.saarland.de/app-article/geobasisdatenuebersicht/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.sl aoi=aoi_SL output=dop_SL -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.sl.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.sl* downloads and imports [digital orthophotos (DOP)](https://geoportal.saarland.de/app-article/geobasisdatenuebersicht/) for Saarland (SL) and area of interest using the respective [WMS](https://geoportal.saarland.de/freewms/dop2025?).
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland - Namensnennung - Version 2.0,
url: [https://www.govdata.de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0),
source: (c) GeoBasis DE/LVGL-SL (2026) ([Landesamt für Vermessung, Geoinformation und Landentwicklung Saarland](https://geoportal.saarland.de/app-article/geobasisdatenuebersicht/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.sl aoi=aoi_SL output=dop_SL -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

