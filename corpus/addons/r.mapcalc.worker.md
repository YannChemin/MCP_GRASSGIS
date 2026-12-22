# r.mapcalc.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.mapcalc.worker`
> **Language**: make, python. Entry point: `r.mapcalc.worker.py`.
> **Status**: local source; not necessarily published online.

Runs r.mapcalc as a worker in different mapsets.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| region | string | yes | no |  | Saved region to use r.mapcalc on. Add @<source_mapset> to the region if it lies outside the current mapset |
| newmapset | string | yes | no |  | Name of new mapset to run r.mapcalc in |
| expression | string | yes | no |  | Mapcalc expression to be calculated. Add @<source_mapset> to the individual maps used in the expression |

## Source map

- `r.mapcalc.worker.py`: `main@62`

## Documentation found in the project

<!-- source: r.mapcalc.worker.html -->

## DESCRIPTION

*r.import.worker* is a worker module for the parallel execution of **r.mapcalc** in different mapsets. Along with the name of the new mapset, it requires a r.mapcalc expression and a saved region as input. For both it is required to add the source-mapset suffix.

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.mapcalc.worker.md -->

## DESCRIPTION

*r.import.worker* is a worker module for the parallel execution of
**r.mapcalc** in different mapsets. Along with the name of the new
mapset, it requires a r.mapcalc expression and a saved region as input.
For both it is required to add the source-mapset suffix.

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

