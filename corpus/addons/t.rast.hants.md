# t.rast.hants

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast.hants`
> **Language**: make, python. Entry point: `t.rast.hants.py`.
> **Status**: local source; not necessarily published online.

Applies HANTS to a space time raster dataset.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Register Null maps
- `-l` Reject low outliers
- `-h` Reject high outliers
- `-i` Do not extrapolate, only interpolate

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| nf | integer | yes | no |  | Number of frequencies |
| fet | double | no | no |  | Fit error tolerance |
| dod | integer | no | no | 0 | Degree of over-determination |
| lo,hi | double | no | no |  | Ignore values outside this range |

## Source map

- `t.rast.hants.py`: `main@105`

## Documentation found in the project

<!-- source: t.rast.hants.html -->

## DESCRIPTION

*t.rast.hants* uses [r.hants](r.hants.html) to filter map values and fill gaps in a space time raster dataset (STRDS).

The user must provide an input and an output space time raster dataset The resulting STRDS will have the same temporal resolution as the input dataset. All maps will be processed using the current region settings.

The user can select a subset of the input space time raster dataset for processing using a SQL WHERE statement. The number of CPU's to be used for parallel processing can be specified with the *nprocs* option to speedup the computation on multi-core system.

## SEE ALSO

*[r.hants](r.hants.html), [t.info](t.info.html), [g.region](g.region.html), [r.mask](r.mask.html)*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.hants.md -->

## DESCRIPTION

*t.rast.hants* uses [r.hants](r.hants.md) to filter map values and fill
gaps in a space time raster dataset (STRDS).

The user must provide an input and an output space time raster dataset
The resulting STRDS will have the same temporal resolution as the input
dataset. All maps will be processed using the current region settings.

The user can select a subset of the input space time raster dataset for
processing using a SQL WHERE statement. The number of CPU's to be used
for parallel processing can be specified with the *nprocs* option to
speedup the computation on multi-core system.

## SEE ALSO

*[r.hants](r.hants.md), [t.info](t.info.md), [g.region](g.region.md),
[r.mask](r.mask.md)*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

