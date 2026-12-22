# r.dop.import.mv

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.mv`
> **Language**: make, python. Entry point: `r.dop.import.mv.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Mecklenburg-Vorpommern and AOI.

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

- `r.dop.import.mv.py`: `cleanup@124`, `main@134`

## Documentation found in the project

<!-- source: r.dop.import.mv.html -->

## DESCRIPTION

*r.dop.import.mv* downloads and imports [digital orthophotos (DOP)](https://laiv.geodaten-mv.de/afgvk/Luftbilder/Beschreibung?produkt=DOP) for Mecklenburg-Vorpommern (MV) and area of interest.  
The data can be used when referencing the source:  
id: CC BY 4.0,  
name: Namensnennung 4.0 International,  
url: <https://creativecommons.org/licenses/by/4.0/>,  
source: (c) GeoBasis-DE/M-V  
([LAIV-MV](https://www.laiv-mv.de/Geoinformation/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.mv aoi=aoi_MV output=dop_MV -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.mv.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.mv* downloads and imports [digital orthophotos (DOP)](https://laiv.geodaten-mv.de/afgvk/Luftbilder/Beschreibung?produkt=DOP) for Mecklenburg-Vorpommern (MV) and area of interest.
The data can be used when referencing the source:
id: CC BY 4.0,
name: Namensnennung 4.0 International,
url: [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/),
source: (c) GeoBasis-DE/M-V
([LAIV-MV](https://www.laiv-mv.de/Geoinformation/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.mv aoi=aoi_MV output=dop_MV -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

