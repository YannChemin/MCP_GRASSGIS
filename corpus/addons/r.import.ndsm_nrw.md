# r.import.ndsm_nrw

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/r.import.ndsm_nrw`
> **Language**: make, python. Entry point: `r.import.ndsm_nrw.py`.
> **Status**: local source; not necessarily published online.

Calculates nDSM from DSM and digital terrain model (DTM) data.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| directory |  | no | no |  | Directory path where to download and temporarily store the DTM data. If not set, the data will be downloaded to a temporary directory. The downloaded data will be removed after the import. |
| dsm | string | yes | no |  | Name of input DSM raster map |
| output_ndsm | string | yes | no |  | Name for output nDSM raster map |
| dtm | string | no | no |  | Name of input DTM map. If none is defined, NRW DTM is downloaded automatically |
| output_dtm | string | no | no |  | Name for output DTM raster map |

## Source map

- `r.import.ndsm_nrw.py`: `cleanup@85`, `freeRAM@107`, `test_memory@131`, `main@149`

## Documentation found in the project

<!-- source: r.import.ndsm_nrw.html -->

## DESCRIPTION

*r.import.ndsm_nrw* calculates an nDSM by subtracting input digital terrain model (DTM) data (defined by the **dtm** parameter) from an input DSM indicated by the **dsm** parameter. If no DTM is defined, NRW DTM data is automatically imported using [r.import.dtm_nrw](r.import.dtm_nrw.html). Potential NoData areas in the **dsm** are filled beforehand by *r.fillnulls.html* and both rasters are resampled to a common grid. The final nDSM is resampled to match the extent and resolution of the current computational region.

## EXAMPLE

<div class="code">

    r.import.ndsm_nrw dsm=laz_import_dsm output_ndsm=ndsm memory=8000

</div>

## SEE ALSO

*[r.import.dtm_nrw](r.import.dtm_nrw.html), [r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## AUTHORS

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.import.ndsm_nrw.md -->

## DESCRIPTION

*r.import.ndsm_nrw* calculates an nDSM by subtracting input digital
terrain model (DTM) data (defined by the **dtm** parameter) from an
input DSM indicated by the **dsm** parameter. If no DTM is defined, NRW
DTM data is automatically imported using
[r.import.dtm_nrw](r.import.dtm_nrw.md). Potential NoData areas in the
**dsm** are filled beforehand by *r.fillnulls.html* and both rasters are
resampled to a common grid. The final nDSM is resampled to match the
extent and resolution of the current computational region.

## EXAMPLE

```sh
r.import.ndsm_nrw dsm=laz_import_dsm output_ndsm=ndsm memory=8000
```

## SEE ALSO

*[r.import.dtm_nrw](r.import.dtm_nrw.md),
[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## AUTHORS

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

