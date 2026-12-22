# r.dop.import.nw

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.nw`
> **Language**: make, python. Entry point: `r.dop.import.nw.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Nordrhein-Westfalen and AOI.

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory
- `-r` Use native data resolution

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| download_dir |  | no | no |  | Path to download folder |
| hist_year |  | no |  |  | Download historic data for given year. |
| nprocs | integer | no | no | -2 | Number of cores for multiprocessing, -2 is the number of available cores - 1 |
| metadata_file | string | no |  |  | Temporary file for metadata URLs |

## Source map

- `r.dop.import.nw.py`: `cleanup@131`, `main@141`

## Documentation found in the project

<!-- source: r.dop.import.nw.html -->

## DESCRIPTION

*r.dop.import.nw* downloads and imports [digital orthophotos (DOP)](https://www.opengeodata.nrw.de/produkte/geobasis/lusat/akt/dop/dop_jp2_f10/) for Nordrhein-Westfalen (NW) and area of interest.  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland - Zero - Version 2.0,  
url: <https://www.govdata.de/dl-de/zero-2-0>,  
source: (c) Landesbetrieb Information und Technik Nordrhein-Westfalen  
([IT.NRW](https://www.opengeodata.nrw.de/produkte/geobasis/lusat/akt/dop/dop_jp2_f10/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.nw aoi=aoi_NW output=dop_NW -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.nw.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.nw* downloads and imports [digital orthophotos (DOP)](https://www.opengeodata.nrw.de/produkte/geobasis/lusat/akt/dop/dop_jp2_f10/) for Nordrhein-Westfalen (NW) and area of interest.
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland - Zero - Version 2.0,
url: [https://www.govdata.de/dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0),
source: (c) Landesbetrieb Information und Technik Nordrhein-Westfalen
([IT.NRW](https://www.opengeodata.nrw.de/produkte/geobasis/lusat/akt/dop/dop_jp2_f10/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.nw aoi=aoi_NW output=dop_NW -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

