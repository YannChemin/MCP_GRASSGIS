# r.dop.import.st

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.st`
> **Language**: make, python. Entry point: `r.dop.import.st.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Sachsen-Anhalt and AOI.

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

- `r.dop.import.st.py`: `cleanup@123`, `main@133`

## Documentation found in the project

<!-- source: r.dop.import.st.html -->

## DESCRIPTION

*r.dop.import.st* downloads and imports [digital orthophotos (DOP)](https://www.lvermgeo.sachsen-anhalt.de/de/gdp-open-data.html) for Sachsen-Anhalt (ST) and area of interest.  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland - Namensnennung - Version 2.0,  
url: <https://www.govdata.de/dl-de/by-2-0>,  
source: (c) GeoBasis-DE/LVermGeo ST  
([LVermGeo ST](https://www.lvermgeo.sachsen-anhalt.de/de/gdp-open-data.html))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.st aoi=aoi_ST output=dop_ST -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.st.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.st* downloads and imports [digital orthophotos (DOP)](https://www.lvermgeo.sachsen-anhalt.de/de/gdp-open-data.html) for Sachsen-Anhalt (ST) and area of interest.
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland - Namensnennung - Version 2.0,
url: [https://www.govdata.de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0),
source: (c) GeoBasis-DE/LVermGeo ST
([LVermGeo ST](https://www.lvermgeo.sachsen-anhalt.de/de/gdp-open-data.html))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.st aoi=aoi_ST output=dop_ST -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

