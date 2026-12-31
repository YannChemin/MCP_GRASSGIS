# v.stream.inbasin

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.stream.inbasin`
> **Language**: make, python. Entry point: `v.stream.inbasin.py`.
> **Status**: local source; not necessarily published online.

Subset a stream network into just one of its basins

## Interface (from parser directives / C definitions)

Flags:

- `-s` Snap provided coordinates to nearest segment endpoint

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_streams |  | yes |  |  | Stream network |
| input_basins |  | no |  |  | Subbasins built alongside stream network |
| draindir |  | no |  |  | Drainage directions (needed if exact coordinates used) |
| cat |  | no |  |  | Farthest downstream segment category |
| output_basin |  | no |  |  | Vector output drainage basin |
| output_streams |  | no |  |  | Streams within vector output drainage basin |
| output_pour_point |  | no |  |  | Basin outlet |

## Source map

- `v.stream.inbasin.py`: `find_upstream_segments@110`, `main@117`

## Documentation found in the project

<!-- source: v.stream.inbasin.html -->

## DESCRIPTION

*v.stream.inbasin* uses the output of *v.stream.network* to select only those streams (and sub-basins) that are upstream of (and inclusive of) a selected link in the network. It is used as a step to develop GSFLOW model inputs for a watershed, but need not be exclusively used for that purpose. *v.stream.inbasin* expects the stream network attributes created by *v.stream.network* and named using the names *v.stream.network* uses by default. In other words, *v.stream.inbasin* will work on the output *v.stream.network* with default attribute names.

## REFERENCES

- Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.
- Ng, G-H. Crystal, Andrew D. Wickert, Lauren D. Somers, Leila Saberi, Collin Cronkite-Ratcliff, Richard G. Niswonger, and Jeffrey M. McKenzie. "GSFLOW–GRASS v1. 0.0: GIS-enabled hydrologic modeling of coupled groundwater–surface-water systems." *Geoscientific Model Development* 11 (2018): 4755-4777. [DOI 10.5194/gmd-11-4755-2018](https://doi.org/10.5194/gmd-11-4755-2018)

## SEE ALSO

*[v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.segments](v.gsflow.segments.html), [v.stream.network](v.stream.network.html)*

## AUTHOR

Andrew D. Wickert

<!-- source: v.stream.inbasin.md -->

## DESCRIPTION

*v.stream.inbasin* uses the output of *v.stream.network* to select only
those streams (and sub-basins) that are upstream of (and inclusive of) a
selected link in the network. It is used as a step to develop GSFLOW
model inputs for a watershed, but need not be exclusively used for that
purpose. *v.stream.inbasin* expects the stream network attributes
created by *v.stream.network* and named using the names
*v.stream.network* uses by default. In other words, *v.stream.inbasin*
will work on the output *v.stream.network* with default attribute names.

## REFERENCES

- Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
    Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
    vegetation in the hydrological response of tropical glaciated
    watersheds to climate change, in AGU Fall Meeting Abstracts,
    H13L–1590, San Francisco, CA.
- Ng, G-H. Crystal, Andrew D. Wickert, Lauren D. Somers, Leila Saberi,
    Collin Cronkite-Ratcliff, Richard G. Niswonger, and Jeffrey M.
    McKenzie. "GSFLOW–GRASS v1. 0.0: GIS-enabled hydrologic modeling of
    coupled groundwater–surface-water systems." *Geoscientific Model
    Development* 11 (2018): 4755-4777.
    [DOI 10.5194/gmd-11-4755-2018](https://doi.org/10.5194/gmd-11-4755-2018)

## SEE ALSO

*[v.gsflow.hruparams](v.gsflow.hruparams.md),
[v.gsflow.segments](v.gsflow.segments.md),
[v.stream.network](v.stream.network.md)*

## AUTHOR

Andrew D. Wickert

