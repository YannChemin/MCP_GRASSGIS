# r.import.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.import.worker`
> **Language**: make, python. Entry point: `r.import.worker.py`.
> **Status**: local source; not necessarily published online.

Runs r.import as a worker in different mapsets.

## Interface (from parser directives / C definitions)

Flags:

- `-e` Estimate resolution only
- `-n` Do not perform region cropping optimization
- `-l` Force Lat/Lon maps to fit into geographic coordinates (90N,S; 180E,W)
- `-o` Assume that the dataset has the same projection as the current location

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Name of new mapset to run r.import |
| name | string | yes | no |  | Name of GDAL dataset to be imported |
| band | integer | no | yes |  | Input band(s) to select (default is all bands) |
| name | string | no | no |  | Name for output raster map |
| resample | string | no | no | nearest | Resampling method to use for reprojection |
| extent | string | no | no | input | Output raster map extent |
| resolution | string | no | no | estimated | Resolution of output raster map (default: estimated) |
| resolution_value | double | no | no |  | Resolution of output raster map (use with option resolution=value) |
| phrase | string | no | no |  | Title for resultant raster map |

## Source map

- `r.import.worker.py`: `main@160`

## Documentation found in the project

<!-- source: r.import.worker.html -->

## DESCRIPTION

*r.import.worker* is a worker module for the parallel execution of **r.import** in different mapsets.

## SEE ALSO

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.import.worker.md -->

## DESCRIPTION

*r.import.worker* is a worker module for the parallel execution of
**r.import** in different mapsets.

## SEE ALSO

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

