# i.sentinel.parallel.download

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.sentinel/i.sentinel.parallel.download`
> **Language**: make, python. Entry point: `i.sentinel.parallel.download.py`.
> **Status**: local source; not necessarily published online.

Downloads Sentinel-2 images in parallel using i.sentinel.download.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Use scenename/s instead of start/end/producttype to download specific S2 data (specify in the scene_name field)
- `-f` Download each Sentinel-2 datasat into an individual folder within the output folder
- `-e` Use ESA-style scenename/s to download from USGS

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | Full path to settings file (user, password) |
| scene_name |  | no | yes |  | Names of the scenes to be downloaded |
| output |  | no |  |  | Name for output directory where to store downloaded Sentinel data |
| clouds | integer | no |  | 20 | Maximum cloud cover percentage for Sentinel scene |
| producttype | string | no |  | S2MSI2A | Sentinel product type to filter |
| start | string |  |  |  | Start date ('YYYY-MM-DD') |
| end | string |  |  |  | End date ('YYYY-MM-DD') |
| nprocs | integer | no | no | 1 | Number of used CPUs |
| datasource |  |  |  | ESA_COAH | Data-Hub to download scenes from |
| limit | integer | no |  |  | Maximum number of scenes to filter/download |

## Source map

- `i.sentinel.parallel.download.py`: `scenename_split@134`, `main@178`

## Documentation found in the project

<!-- source: i.sentinel.parallel.download.html -->

## DESCRIPTION

*i.sentinel.parallel.download* downloads Sentinel-2 data defined by scene names in parallel using *i.sentinel.download*.  
If no scene names are specified *i.sentinel.parallel.download* downloads data for the computational region set in the mapset; i.e, only products which footprint intersects the current computation region extent (area of interest, AOI) are selected.

## SEE ALSO

*[i.sentinel](i.sentinel.html) module set, [i.sentinel.download](i.sentinel.download.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

<!-- source: i.sentinel.parallel.download.md -->

## DESCRIPTION

*i.sentinel.parallel.download* downloads Sentinel-2 data defined by
scene names in parallel using *i.sentinel.download*.  
If no scene names are specified *i.sentinel.parallel.download* downloads
data for the computational region set in the mapset; i.e, only products
which footprint intersects the current computation region extent (area
of interest, AOI) are selected.

## SEE ALSO

*[i.sentinel](i.sentinel.md) module set,
[i.sentinel.download](i.sentinel.download.md)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

