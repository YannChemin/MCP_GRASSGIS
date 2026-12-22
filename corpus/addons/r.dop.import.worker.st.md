# r.dop.import.worker.st

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.worker.st`
> **Language**: make, python. Entry point: `r.dop.import.worker.st.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports single Digital Orthophotos (DOPs) in Sachsen-Anhalt

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DOP import to |
| download_dir |  | no | no |  | Path to download folder |
| tile_key |  | yes |  |  | Key of tile-DOP to import |
| item_id |  | yes |  |  | Numeric tile ID for the ST mapdownloader |
| name | string | yes | no |  | Name for new mapset |
| orig_region |  | yes |  |  | Original region |
| resolution_to_import |  | no |  |  | Resolution of region, for which DOP will be imported |
| raster_name |  |  |  |  | Name of raster output |

## Source map

- `r.dop.import.worker.st.py`: `cleanup@133`, `download_dop_st@158`, `main@224`

## Documentation found in the project

<!-- source: r.dop.import.worker.st.html -->

## DESCRIPTION

*r.dop.import.worker.st* is used within *r.dop.import.st* to import the  
DOPs in parallel.

## SEE ALSO

- [r.dop.import.st](r.dop.import.st),
- [r.buildvrt](r.buildvrt),
- [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
- [v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.worker.st.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.worker.st* is used within *r.dop.import.st* to import the
DOPs in parallel.

## SEE ALSO

* [r.dop.import.st](r.dop.import.st),
* [r.buildvrt](r.buildvrt),
* [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
* [v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

