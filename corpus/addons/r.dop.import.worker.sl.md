# r.dop.import.worker.sl

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.worker.sl`
> **Language**: make, python. Entry point: `r.dop.import.worker.sl.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports single Digital Orthophotos (DOPs) in Saarland

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DOP import to |
| download_dir |  | no | no |  | Path to download folder |
| tile_key |  | yes |  |  | Key of tile-DOP to import |
| tile_url |  | yes |  |  | URL of tile-DOP to import |
| layer_name_cir |  | yes |  |  | Layer name of CIR tile-DOP to import |
| layer_name_rgb |  | yes |  |  | Layer name of RGB tile-DOP to import |
| name | string | yes | no |  | Name for new mapset |
| orig_region |  | yes |  |  | Original region |
| resolution_to_import |  | yes |  |  | Native resolution for downloading DOP tiles from WMS |
| raster_name |  |  |  |  | Name of raster output |

## Source map

- `r.dop.import.worker.sl.py`: `cleanup@117`, `main@130`

## Documentation found in the project

<!-- source: r.dop.import.worker.sl.html -->

## DESCRIPTION

*r.dop.import.worker.sl* is used within *r.dop.import.sl* to import the DOPs in parallel.

## SEE ALSO

- [r.dop.import](r.dop.import),
- [r.dop.import.sl](r.dop.import.sl),
- [r.buildvrt](https://grass.osgeo.org/grass-stable/manuals/r.buildvrt),
- [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
- [v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dop.import.worker.sl.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dop.import.worker.sl* is used within *r.dop.import.sl* to import the DOPs in parallel.

## SEE ALSO

* [r.dop.import](r.dop.import),
* [r.dop.import.sl](r.dop.import.sl),
* [r.buildvrt](https://grass.osgeo.org/grass-stable/manuals/r.buildvrt),
* [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
* [v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

