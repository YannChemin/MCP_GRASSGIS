# r.dop.import.sn

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.sn`
> **Language**: make, python. Entry point: `r.dop.import.sn.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Sachsen and aoi.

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

- `r.dop.import.sn.py`: `cleanup@125`, `main@135`

## Documentation found in the project

<!-- source: r.dop.import.sn.html -->

## DESCRIPTION

*r.dop.import.sn* downloads and imports [digital orthophotos (DOP)](https://www.geodaten.sachsen.de/batch-download-4719.html) for Sachsen (SN) and area of interest.  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland - Zero - Version 2.0,  
url: <https://www.govdata.de/dl-de/zero-2-0>,  
source: (c) Landesamt für Geobasisinformation Sachsen  
([GeoSN](https://www.geodaten.sachsen.de/batch-download-4719.html))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.nw aoi=aoi_SN output=dop_SN -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.sn.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.sn* downloads and imports [digital orthophotos (DOP)](https://www.geodaten.sachsen.de/batch-download-4719.html) for Sachsen (SN) and area of interest.
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland - Zero - Version 2.0,
url: [https://www.govdata.de/dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0),
source: (c) Landesamt für Geobasisinformation Sachsen
([GeoSN](https://www.geodaten.sachsen.de/batch-download-4719.html))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.nw aoi=aoi_SN output=dop_SN -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

