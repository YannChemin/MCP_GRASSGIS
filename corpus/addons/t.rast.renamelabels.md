# t.rast.renamelabels

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast.renamelabels`
> **Language**: make, python. Entry point: `t.rast.renamelabels.py`.
> **Status**: local source; not necessarily published online.

Rename semantic labels in a given STRDS.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| new | string | yes | yes |  | new band names |
| old | string | no | yes |  | old band names |

## Source map

- `t.rast.renamelabels.py`: `main@57`

## Documentation found in the project

<!-- source: t.rast.renamelabels.html -->

## DESCRIPTION

*t.rast.renamelabels* renames semantic labels in a strds, creating a new strds.

This is a helper module for the openeo GRASS driver and not supposed to be used outside this context.

## SEE ALSO

*[t.rast.extract](t.rast.extract.html), [i.band.library](i.band.library.html), [r.semantic.label](r.semantic.label.html)*

[Temporal data processing Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.renamelabels.md -->

## DESCRIPTION

*t.rast.renamelabels* renames semantic labels in a strds, creating a new
strds.

This is a helper module for the openeo GRASS driver and not supposed to
be used outside this context.

## SEE ALSO

*[t.rast.extract](t.rast.extract.md),
[i.band.library](i.band.library.md),
[r.semantic.label](r.semantic.label.md)*

[Temporal data processing
Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

