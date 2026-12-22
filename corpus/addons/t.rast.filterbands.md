# t.rast.filterbands

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast.filterbands`
> **Language**: make, python. Entry point: `t.rast.filterbands.py`.
> **Status**: local source; not necessarily published online.

Extract selected bands from a given STRDS.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| method |  |  |  | equal |  |
| bands | string | no | yes |  | Bands can be real or common band names |
| min,max | double | no | yes |  | Wavelengths are defined by min, max |
| nprocs | integer | no | no | 1 | Number of r.mapcalc processes to run in parallel |

## Source map

- `t.rast.filterbands.py`: `main@74`

## Documentation found in the project

<!-- source: t.rast.filterbands.html -->

## DESCRIPTION

*t.rast.filterbands* extracts selected bands from a strds.

This module is a front-end for *[t.rast.extract](t.rast.extract.html)*.

## SEE ALSO

*[t.rast.extract](t.rast.extract.html), [i.band.library](i.band.library.html), [r.semantic.label](r.semantic.label.html)*

[Temporal data processing Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.filterbands.md -->

## DESCRIPTION

*t.rast.filterbands* extracts selected bands from a strds.

This module is a front-end for *[t.rast.extract](t.rast.extract.md)*.

## SEE ALSO

*[t.rast.extract](t.rast.extract.md),
[i.band.library](i.band.library.md),
[r.semantic.label](r.semantic.label.md)*

[Temporal data processing
Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

