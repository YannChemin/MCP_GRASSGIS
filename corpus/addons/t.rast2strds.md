# t.rast2strds

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast2strds`
> **Language**: make, python. Entry point: `t.rast2strds.py`.
> **Status**: local source; not necessarily published online.

Creates a new strds from an existing raster and an existing strds.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  | Name of an existing space time raster dataset |
| raster |  |  |  |  | Name of an existing raster map |
| bandname | string |  |  |  | band name |

## Source map

- `t.rast2strds.py`: `main@59`

## Documentation found in the project

<!-- source: t.rast2strds.html -->

## DESCRIPTION

*t.rast2strds* takes an input raster and an input strds and puts the raster into a new strds, taking temporal information from the input strds.

## NOTES

Temporal databases stored in other mapsets can be used as long as they are in the user's current mapset search path (managed with [g.mapsets](g.mapsets.html)).

## SEE ALSO

*[t.info](t.info.html), [t.register](t.register.html),*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast2strds.md -->

## DESCRIPTION

*t.rast2strds* takes an input raster and an input strds and puts the
raster into a new strds, taking temporal information from the input
strds.

## NOTES

Temporal databases stored in other mapsets can be used as long as they
are in the user's current mapset search path (managed with
[g.mapsets](g.mapsets.md)).

## SEE ALSO

*[t.info](t.info.md), [t.register](t.register.md),*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

