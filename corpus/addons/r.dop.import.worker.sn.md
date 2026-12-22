# r.dop.import.worker.sn

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.worker.sn`
> **Language**: make, python. Entry point: `r.dop.import.worker.sn.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports single Digital Orthophotos (DOPs) in Sachsen

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DOP import to |
| download_dir |  | no | no |  | Path to download folder |
| tile_key |  | yes |  |  | Key of tile-DOP to import |
| tile_url |  | yes |  |  | URL of tile-DOP to import |
| name | string | yes | no |  | Name for new mapset |
| orig_region |  | yes |  |  | Original region |
| resolution_to_import |  | no |  |  | Resolution of region, for which DOP will be imported |
| raster_name |  |  |  |  | Name of raster output |

## Source map

- `r.dop.import.worker.sn.py`: `cleanup@119`, `main@138`

## Documentation found in the project

<!-- source: r.dop.import.worker.sn.html -->

## DESCRIPTION

*r.dop.import.worker.sn* is used within *r.dop.import.sn* to import the DOPs in parallel.

## SEE ALSO

- [r.dop.import.sn](r.dop.import.nw),
- [r.buildvrt](r.buildvrt),
- [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
- [v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.worker.sn.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.worker.sn* is used within *r.dop.import.sn* to import the DOPs in parallel.

## SEE ALSO

* [r.dop.import.sn](r.dop.import.nw),
* [r.buildvrt](r.buildvrt),
* [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
* [v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

