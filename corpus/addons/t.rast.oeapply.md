# t.rast.oeapply

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast.oeapply`
> **Language**: make, python. Entry point: `t.rast.oeapply.py`.
> **Status**: local source; not necessarily published online.

Preserve semantic labels in t.rast.mapcalc.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Register Null maps
- `-s` Check the spatial topology of temporally related maps and process only spatially related maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| expression | string | yes | no |  | Spatio-temporal mapcalc expression |
| basename |  | yes |  |  | A numerical suffix separated by an underscore will be attached to create a unique identifier |
| nprocs | integer | no | no | 1 | Number of r.mapcalc processes to run in parallel |

## Source map

- `t.rast.oeapply.py`: `main@79`

## Documentation found in the project

<!-- source: t.rast.oeapply.html -->

## DESCRIPTION

*t.rast.oeapply* is a wrapper for *t.rast.mapcalc* with only one input strds. The difference is that any semantic labels in the input strds are transferred to the output strds.

This module is a helper module for the openeo process *apply*.

## SEE ALSO

*[t.rast.mapcalc](t.rast.mapcalc.html), [i.band.library](i.band.library.html), [r.semantic.label](r.semantic.label.html)*

[Temporal data processing Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.oeapply.md -->

## DESCRIPTION

*t.rast.oeapply* is a wrapper for *t.rast.mapcalc* with only one input
strds. The difference is that any semantic labels in the input strds are
transferred to the output strds.

This module is a helper module for the openeo process *apply*.

## SEE ALSO

*[t.rast.mapcalc](t.rast.mapcalc.md),
[i.band.library](i.band.library.md),
[r.semantic.label](r.semantic.label.md)*

[Temporal data processing
Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

