# r.dop.import.th

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.th`
> **Language**: make, python. Entry point: `r.dop.import.th.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Thüringen and AOI.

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

- `r.dop.import.th.py`: `cleanup@119`, `main@129`

## Documentation found in the project

<!-- source: r.dop.import.th.html -->

## DESCRIPTION

*r.dop.import.th* downloads and imports [digital orthophotos (DOP)](https://geoportal.thueringen.de/gdi-th/download-offene-geodaten/download-luftbilder-und-orthophotos) for Thüringen (TH) and area of interest using the respective  
[WMS](https://geoportal.thueringen.de/gdi-th/download-offene-geodaten/darstellungs-und-downloaddienste).  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland Namensnennung 2.0,  
url: <https://www.govdata.de/dl-de/by-2-0>,  
source: (c) GDI-Th, Freistaat Thueringen  
([GDI-Th](https://geoportal.thueringen.de/gdi-th/download-offene-geodaten/download-luftbilder-und-orthophotos))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.th aoi=aoi_TH output=dop_TH -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.th.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.th* downloads and imports [digital orthophotos (DOP)](https://geoportal.thueringen.de/gdi-th/download-offene-geodaten/download-luftbilder-und-orthophotos) for Thüringen (TH) and area of interest using the respective
[WMS](https://geoportal.thueringen.de/gdi-th/download-offene-geodaten/darstellungs-und-downloaddienste).
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland Namensnennung 2.0,
url: [https://www.govdata.de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0),
source: (c) GDI-Th, Freistaat Thueringen
([GDI-Th](https://geoportal.thueringen.de/gdi-th/download-offene-geodaten/download-luftbilder-und-orthophotos))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.th aoi=aoi_TH output=dop_TH -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

