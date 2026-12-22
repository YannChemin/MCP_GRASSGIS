# r.dop.import.he

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.he`
> **Language**: make, python. Entry point: `r.dop.import.he.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Hessen and aoi.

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

- `r.dop.import.he.py`: `cleanup@119`, `main@129`

## Documentation found in the project

<!-- source: r.dop.import.he.html -->

## DESCRIPTION

*r.dop.import.he* downloads and imports [digital orthophotos (DOP)](https://hvbg.hessen.de/landesvermessung/geotopographie/luftbilder/digitale-orthophotos-true-orthophoto) for Hessen (HE) and area of interest using the respective [WMS](https://www.geoportal.hessen.de/mapbender/php/mod_showMetadata.php?resource=layer&layout=tabs&redirectToMetadataUrl=1&id=52119).  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland - Zero - Version 2.0,  
url: <https://www.govdata.de/dl-de/zero-2-0>,  
source: (c) Hessische Verwaltung für Bodenmanagement und Geoinformation  
([HVBG](https://hvbg.hessen.de/landesvermessung/geotopographie/luftbilder/digitale-orthophotos-true-orthophoto))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.he aoi=aoi_HE output=dop_HE -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.he.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.he* downloads and imports [digital orthophotos (DOP)](https://hvbg.hessen.de/landesvermessung/geotopographie/luftbilder/digitale-orthophotos-true-orthophoto) for Hessen (HE) and area of interest using the respective [WMS](https://www.geoportal.hessen.de/mapbender/php/mod_showMetadata.php?resource=layer&layout=tabs&redirectToMetadataUrl=1&id=52119).
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland - Zero - Version 2.0,
url: [https://www.govdata.de/dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0),
source: (c) Hessische Verwaltung für Bodenmanagement und Geoinformation
([HVBG](https://hvbg.hessen.de/landesvermessung/geotopographie/luftbilder/digitale-orthophotos-true-orthophoto))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.he aoi=aoi_HE output=dop_HE -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

