# r.dem.wcs.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dem.import/r.dem.wcs.worker`
> **Language**: make, python. Entry point: `r.dem.wcs.worker.py`.
> **Status**: local source; not necessarily published online.

Imports single Digital Elevation Models (DEMs) via WCS

## Interface (from parser directives / C definitions)

Flags:

- `-r` Use native DEM resolution

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DEM import to |
| download_dir |  | no | no |  | Path to download folder |
| tile_key |  | yes |  |  | Key of tile-DEM to import |
| tile_url |  | yes |  |  | WCS URL of tile-DEM to import |
| layer_names |  | yes | yes |  | Layer name of tile-DEM to import |
| name | string | yes | no |  | Name for new mapset |
| orig_region |  | yes |  |  | Original region |
| resolution_to_import |  | no |  |  | Resolution of region, for which DEM will be imported (only if flag r not set) |
| raster_name |  |  |  |  | Name of raster output |

## Source map

- `r.dem.wcs.worker.py`: `cleanup@113`, `main@125`

## Documentation found in the project

<!-- source: r.dem.wcs.worker.html -->

## DESCRIPTION

*r.dem.wcs.worker* is used within *r.dem.import* to import DEMs from WCS in parallel.  
The Worker is currently used in:  
Baden-Württemberg (BW) [DTM](r.dtm.import.bw.md)  
Sachsen-Anhalt (ST) [DTM](r.dtm.import.st.md) and [DSM](r.dsm.import.st.md)

## SEE ALSO

*[r.dem.import](r.dem.import), [r.dtm.import.st](r.dtm.import.st),  
[r.buildvrt](https://grass.osgeo.org/grass-stable/manuals/r.buildvrt),  
[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),  
[v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)*

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Kim Kaiser, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.dem.wcs.worker.md -->

<!-- markdownlint-disable MD041 -->
## DESCRIPTION

*r.dem.wcs.worker* is used within *r.dem.import* to import DEMs from WCS in parallel.  
The Worker is currently used in:  
Baden-Württemberg (BW) [DTM](r.dtm.import.bw.md)  
Sachsen-Anhalt (ST) [DTM](r.dtm.import.st.md) and [DSM](r.dsm.import.st.md)

## SEE ALSO

*[r.dem.import](r.dem.import), [r.dtm.import.st](r.dtm.import.st),
[r.buildvrt](https://grass.osgeo.org/grass-stable/manuals/r.buildvrt),
[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
[v.check.federal_state](https://mundialis.github.io/v.check.federal_state/)*

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Kim Kaiser, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Lina Krisztian, [mundialis GmbH & Co. KG](https://www.mundialis.de/)  
Leon Louwarts, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

