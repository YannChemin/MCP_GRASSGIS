# r.dop.import.by

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.by`
> **Language**: make, python. Entry point: `r.dop.import.by.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Bayern and AOI.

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

- `r.dop.import.by.py`: `cleanup@119`, `main@129`

## Documentation found in the project

<!-- source: r.dop.import.by.html -->

## DESCRIPTION

*r.dop.import.by* downloads and imports [digital orthophotos (DOP)](https://geodaten.bayern.de/opengeodata/) for Bayern (BY) and area of interest using the respective [WMS](https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=dop20rgb&active=SERVICE).  
The data can be used when referencing the source:  
id: CC BY 4.0,  
name: Namensnennung 4.0 International,  
url: <https://creativecommons.org/licenses/by/4.0/>,  
source: (c) Bayerische Vermessungsverwaltung ([Bayerische  
Vermessungsverwaltung](https://geodaten.bayern.de/opengeodata/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.by aoi=aoi_BY output=dop_BY -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.by.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.by* downloads and imports [digital orthophotos (DOP)](https://geodaten.bayern.de/opengeodata/) for Bayern (BY) and area of interest using the respective [WMS](https://geodaten.bayern.de/opengeodata/OpenDataDetail.html?pn=dop20rgb&active=SERVICE).
The data can be used when referencing the source:
id: CC BY 4.0,
name: Namensnennung 4.0 International,
url: [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/),
source: (c) Bayerische Vermessungsverwaltung ([Bayerische
Vermessungsverwaltung](https://geodaten.bayern.de/opengeodata/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.by aoi=aoi_BY output=dop_BY -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

