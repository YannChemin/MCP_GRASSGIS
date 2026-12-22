# r.import.dtm_nrw

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/r.import.dtm_nrw`
> **Language**: make, python. Entry point: `r.import.dtm_nrw.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports the NRW digital terrain model (DTM) 1m into the current mapset.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| directory |  | no | no |  | Directory path where to download and temporarily store the digital terrain model (DTM) data. If not set, the data will be downloaded to a temporary directory. The downloaded data will be removed after the import. |
| output | string | yes | no |  | Name of output digital terrain model (DTM) raster map |

## Source map

- `r.import.dtm_nrw.py`: `cleanup@73`, `freeRAM@123`, `test_memory@150`, `transform_coord@168`, `get_required_tiles@189`, `createTMPlocation@238`, `get_actual_location@286`, `main@307`

## Documentation found in the project

<!-- source: r.import.dtm_nrw.html -->

## DESCRIPTION

*r.import.dtm_nrw* downloads and imports the NRW digital terrain model (DTM) 1m into the current mapset. Only the extent of the current region is downloaded and imported with a 1m resolution. Note that data is only available for NRW and will be imported on a best-effort basis: If the current region exceeds NRW, all available DTM data for the region is still imported, but GRASS will give a warning.

## EXAMPLE

<div class="code">

    r.import.dtm output=dtm_1m

</div>

## SEE ALSO

*[r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html)*

## REFERENCES

- [download source](https://www.opengeodata.nrw.de/produkte/geobasis/hm/dtm1_xyz/dtm1_xyz/)
- [metadata](https://www.bezreg-koeln.nrw.de/brk_internet/geobasis/hoehenmodelle/digitale_gelaendemodelle/gelaendemodell/index.html)

## AUTHORS

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.import.dtm_nrw.md -->

## DESCRIPTION

*r.import.dtm_nrw* downloads and imports the NRW digital terrain model
(DTM) 1m into the current mapset. Only the extent of the current region
is downloaded and imported with a 1m resolution. Note that data is only
available for NRW and will be imported on a best-effort basis: If the
current region exceeds NRW, all available DTM data for the region is
still imported, but GRASS will give a warning.

## EXAMPLE

```sh
r.import.dtm output=dtm_1m
```

## SEE ALSO

*[r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html)*

## REFERENCES

- [download
  source](https://www.opengeodata.nrw.de/produkte/geobasis/hm/dtm1_xyz/dtm1_xyz/)
- [metadata](https://www.bezreg-koeln.nrw.de/brk_internet/geobasis/hoehenmodelle/digitale_gelaendemodelle/gelaendemodell/index.html)

## AUTHORS

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

