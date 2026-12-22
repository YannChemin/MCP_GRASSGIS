# t.rast.mask

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast.mask`
> **Language**: make, python. Entry point: `t.rast.mask.py`.
> **Status**: local source; not necessarily published online.

Mask a STRDS with another STRDS.

## Interface (from parser directives / C definitions)

Flags:

- `-i` Default: keep cells that are not NULL and not zero in the mask
- `-n` Register Null maps
- `-s` Check the spatial topology of temporally related maps and process only spatially related maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| mask |  |  |  |  |  |
| basename |  | yes |  |  | A numerical suffix separated by an underscore will be attached to create a unique identifier |
| nprocs | integer | no | no | 1 | Number of r.mapcalc processes to run in parallel |
| value | string | no | no |  | Default: NULL |

## Source map

- `t.rast.mask.py`: `main@90`

## Documentation found in the project

<!-- source: t.rast.mask.html -->

## DESCRIPTION

*t.rast.mask* applies one strds as a mask to another strds. By default, all cells in the input strds are set to *mask_value* where the mask strds is NULL or zero. This behaviour can be inverted with the *-i* flag, such that all cells in the input strds set to *mask_value* where the mask strds is not NULL and not zero.

Any semantic labels in the input strds are transferred to the output strds.

This module expects several parameters. The resulting space time raster dataset must be specified in the **output** option together with the **basename** of generated raster maps that are registered in the resulting STRDS. Empty maps resulting from map-calculation are not registered by default. This behavior can be changed with the **-n** flag. The flag **-s** can be used to assure that only spatially related maps in the STRDS's are processed. Spatially related means that temporaly related maps overlap in their spatial extent.

## SEE ALSO

*[t.rast.algebra](t.rast.algebra.html), [i.band.library](i.band.library.html), [r.semantic.label](r.semantic.label.html)*

[Temporal data processing Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.mask.md -->

## DESCRIPTION

*t.rast.mask* applies one strds as a mask to another strds. By default,
all cells in the input strds are set to *mask_value* where the mask
strds is NULL or zero. This behaviour can be inverted with the *-i*
flag, such that all cells in the input strds set to *mask_value* where
the mask strds is not NULL and not zero.

Any semantic labels in the input strds are transferred to the output
strds.

This module expects several parameters. The resulting space time raster
dataset must be specified in the **output** option together with the
**basename** of generated raster maps that are registered in the
resulting STRDS. Empty maps resulting from map-calculation are not
registered by default. This behavior can be changed with the **-n**
flag. The flag **-s** can be used to assure that only spatially related
maps in the STRDS's are processed. Spatially related means that
temporaly related maps overlap in their spatial extent.

## SEE ALSO

*[t.rast.algebra](t.rast.algebra.md),
[i.band.library](i.band.library.md),
[r.semantic.label](r.semantic.label.md)*

[Temporal data processing
Wiki](http://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

