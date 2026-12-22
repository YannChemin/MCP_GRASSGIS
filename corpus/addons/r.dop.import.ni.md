# r.dop.import.ni

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.ni`
> **Language**: make, python. Entry point: `r.dop.import.ni.py`.
> **Status**: local source; not necessarily published online.

Downloads DOPs for Niedersachsen and AOI.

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

- `r.dop.import.ni.py`: `cleanup@123`, `main@133`

## Documentation found in the project

<!-- source: r.dop.import.ni.html -->

## DESCRIPTION

*r.dop.import.ni* downloads and imports [digital orthophotos (DOP)](https://ni-lgln-opengeodata.hub.arcgis.com/apps/lgln-opengeodata::digitales-orthophoto-dop/about) for Niedersachsen (NI) and area of interest.  
The data can be used when referencing the source:  
id: CC BY 4.0,  
name: Namensnennung 4.0 International,  
url: <https://creativecommons.org/licenses/by/4.0/>,  
source: (c) LGL-Niedersachsen  
([LGLN](https://ni-lgln-opengeodata.hub.arcgis.com/apps/lgln-opengeodata::digitales-orthophoto-dop/about))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

<div id="cb1" class="sourceCode">

``` sourceCode
r.dop.import.ni aoi=aoi_NI output=dop_NI -r
```

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.ni.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.ni* downloads and imports [digital orthophotos (DOP)](https://ni-lgln-opengeodata.hub.arcgis.com/apps/lgln-opengeodata::digitales-orthophoto-dop/about) for Niedersachsen (NI) and area of interest.
The data can be used when referencing the source:
id: CC BY 4.0,
name: Namensnennung 4.0 International,
url: [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/),
source: (c) LGL-Niedersachsen
([LGLN](https://ni-lgln-opengeodata.hub.arcgis.com/apps/lgln-opengeodata::digitales-orthophoto-dop/about))

## EXAMPLES

### Import DOPs

Import DOPs with native resolution:

```sh
r.dop.import.ni aoi=aoi_NI output=dop_NI -r
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

