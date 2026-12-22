# r.dop.import.rp

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.rp`
> **Language**: make, python. Entry point: `r.dop.import.rp.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Rhineland-Palatine and AOI.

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

- `r.dop.import.rp.py`: `cleanup@123`, `main@133`

## Documentation found in the project

<!-- source: r.dop.import.rp.html -->

## DESCRIPTION

*r.dop.import.rp* downloads and imports [digital orthophotos (DOP)](https://geobasis-rlp.de/data/dop20rgbi/current) for Rhineland-Palatine (RP) and area of interest.  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland - Zero - Version 2.0,  
url: <https://www.govdata.de/dl-de/zero-2-0>,  
source: (c) Landesamt für Vermessung und Geobasisinformation  
Rheinland-Pfalz  
([LVermGeo](https://geobasis-rlp.de/data//dop20rgbi/current/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.rp aoi=aoi output=dop_RP -r
```

</div>

## AUTHORS

Victoria-Leandra Brunn, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.rp.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.rp* downloads and imports [digital orthophotos (DOP)](https://geobasis-rlp.de/data/dop20rgbi/current) for Rhineland-Palatine (RP) and area of interest.
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland - Zero - Version 2.0,
url: [https://www.govdata.de/dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0),
source: (c) Landesamt für Vermessung und Geobasisinformation
Rheinland-Pfalz
([LVermGeo](https://geobasis-rlp.de/data//dop20rgbi/current/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.rp aoi=aoi output=dop_RP -r
```

## AUTHORS

Victoria-Leandra Brunn, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

