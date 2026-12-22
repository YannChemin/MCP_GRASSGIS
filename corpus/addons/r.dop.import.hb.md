# r.dop.import.hb

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.hb`
> **Language**: make, python. Entry point: `r.dop.import.hb.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Bremen, Bremerhaven and AOI.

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

- `r.dop.import.hb.py`: `cleanup@123`, `main@133`

## Documentation found in the project

<!-- source: r.dop.import.hb.html -->

## DESCRIPTION

*r.dop.import.hb* downloads and imports [digital orthophotos (DOP)](https://www.geo.bremen.de/produkte/luftbildprodukte-11703) for Bremen and Bremerhaven (HB) and area of interest using the respective [WMS](https://geodienste.bremen.de/wms_dop_lb).  
The data can be used when referencing the source:  
id: CC-BY 4.0,  
name: Creative Commons Namensnennung 4.0 International,  
url: <https://creativecommons.org/licenses/by/4.0/>,  
source: (c) Landesamt GeoInformation Bremen  
([Geo Bremen](https://www.geo.bremen.de/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.hb aoi=aoi_HB output=dop_HB -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.hb.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.hb* downloads and imports [digital orthophotos (DOP)](https://www.geo.bremen.de/produkte/luftbildprodukte-11703) for Bremen and Bremerhaven (HB) and area of interest using the respective [WMS](https://geodienste.bremen.de/wms_dop_lb).
The data can be used when referencing the source:
id: CC-BY 4.0,
name: Creative Commons Namensnennung 4.0 International,
url: [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/),
source: (c) Landesamt GeoInformation Bremen
([Geo Bremen](https://www.geo.bremen.de/))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.hb aoi=aoi_HB output=dop_HB -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

