# r.dsm.import.be

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dem.import/r.dsm.import.be`
> **Language**: make, python. Entry point: `r.dsm.import.be.py`.
> **Status**: local source; not necessarily published online.

Downloads DSM for Berlin and aoi.

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory
- `-r` Use native data resolution

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| download_dir |  | no | no |  | Path to download folder |
| alignment_raster |  | no |  |  | Name of raster map, used for raster alignment (if not given, dem extent and region resolution is used) |
| metadata_file | string | no |  |  | Temporary file for metadata URLs |

## Source map

- `r.dsm.import.be.py`: `cleanup@115`, `main@131`

## Documentation found in the project

<!-- source: r.dsm.import.be.html -->

## DESCRIPTION

*r.dsm.import.be* downloads and imports [digital surface model (DSM, in German DOM)](https://daten.berlin.de/datensaetze/dom-digitales-oberflachenmodell-5f84f650) for Berlin (BE) and area of interest.  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland Namensnennung 2.0,  
url: <https://www.govdata.de/dl-de/by-2-0>,  
source: (c) FIS-Broker Berlin ([FIS-Broker Berlin](https://fbinter.stadt-berlin.de/fb/))

## EXAMPLE

### Berlin example

Download and import DSM with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dsm.import.be aoi=aoi output=dsm -r
```

</div>

## AUTHORS

Veronica Koess, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dsm.import.be.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dsm.import.be* downloads and imports [digital surface model (DSM, in German DOM)](https://daten.berlin.de/datensaetze/dom-digitales-oberflachenmodell-5f84f650) for Berlin (BE) and area of interest.  
The data can be used when referencing the source:  
id: dl-by-de/2.0,  
name: Datenlizenz Deutschland Namensnennung 2.0,  
url: [https://www.govdata.de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0),  
source: (c) FIS-Broker Berlin ([FIS-Broker Berlin](https://fbinter.stadt-berlin.de/fb/))

## EXAMPLE

### Berlin example

Download and import DSM with native resolution:

```sh
r.dsm.import.be aoi=aoi output=dsm -r
```

## AUTHORS

Veronica Koess, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

