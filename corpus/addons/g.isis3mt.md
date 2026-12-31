# g.isis3mt

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.isis3mt`
> **Language**: make, python. Entry point: `g.isis3mt.py`.
> **Status**: local source; not necessarily published online.

Generates an ISIS3 map template file according to the current GRASS GIS coordinate reference system.

## Interface (from parser directives / C definitions)

Flags:

- `-a` Align ISIS3 data to the extents of the current GRASS region

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| body | string | yes |  |  | Target planetary body |
| out | string | yes |  |  | Filename for the ISIS3 maptemplate to be generated |
| outres | double | no |  |  | Resolution of the ISIS3 projected data (default is: camera resolution) |
| restype | string | no | no | mpp | Resolution type: meters per pixel (mpp) or pixels per degree (ppd) |

## Source map

- `g.isis3mt.py`: `main@139`

## Documentation found in the project

<!-- source: g.isis3mt.html -->

## DESCRIPTION

*g.isis3mt* Generates an ISIS3 map template file according to the current GRASS projection parameters

## NOTE

The ISIS3 user should use `matchmap=yes` in `cam2mapi`.

## AUTHORS

Alessandro Frigeri, INA, Ispra, Italy  
Added to GRASS 7 by Yann Chemin

<!-- source: g.isis3mt.md -->

## DESCRIPTION

*g.isis3mt* Generates an ISIS3 map template file according to the
current GRASS projection parameters

## NOTE

The ISIS3 user should use `matchmap=yes` in `cam2mapi`.

## AUTHORS

Alessandro Frigeri, INA, Ispra, Italy  
Added to GRASS 7 by Yann Chemin

