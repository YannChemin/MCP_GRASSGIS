# r.dop.import.bw

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.bw`
> **Language**: make, python. Entry point: `r.dop.import.bw.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Baden-Württemberg and AOI.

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

- `r.dop.import.bw.py`: `cleanup@122`, `main@132`

## Documentation found in the project

<!-- source: r.dop.import.bw.html -->

## DESCRIPTION

*r.dop.import.bw* downloads and imports [digital orthophotos (DOP)](https://www.lgl-bw.de/Produkte/Open-Data/) for Baden-Württemberg (BW) and area of interest using the respective [WMS](https://metadaten.geoportal-bw.de/geonetwork/srv/ger/catalog.search#/metadata/63985d3a-2be1-25bd-4cf8-ed84a1c7f7b1)  
and [WMS](https://metadaten.geoportal-bw.de/geonetwork/srv/ger/catalog.search#/metadata/4927a198-e9ce-da9a-a5ef-c11f21ff173f).  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland Namensnennung 2.0,  
url: <https://www.govdata.de/dl-de/by-2-0>,  
source: (c) LGL-BW  
([LGL-BW](https://www.lgl-bw.de/Produkte//Luftbildprodukte/DOP20/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.bw aoi=aoi_BW output=dop_BW -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.bw.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.bw* downloads and imports [digital orthophotos (DOP)](https://www.lgl-bw.de/Produkte/Open-Data/) for Baden-Württemberg (BW) and area of interest using the respective [WMS](https://metadaten.geoportal-bw.de/geonetwork/srv/ger/catalog.search#/metadata/63985d3a-2be1-25bd-4cf8-ed84a1c7f7b1)
and [WMS](https://metadaten.geoportal-bw.de/geonetwork/srv/ger/catalog.search#/metadata/4927a198-e9ce-da9a-a5ef-c11f21ff173f).
The data can be used when referencing the source:
id: dl-by-de/2.0,
name: Datenlizenz Deutschland Namensnennung 2.0,
url: [https://www.govdata.de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0),
source: (c) LGL-BW
([LGL-BW](https://www.lgl-bw.de/Produkte//Luftbildprodukte/DOP20/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.bw aoi=aoi_BW output=dop_BW -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

