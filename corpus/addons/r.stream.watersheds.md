# r.stream.watersheds

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.stream.watersheds`
> **Language**: make, shell. Entry point: `r.stream.watersheds.sh`.
> **Status**: local source; not necessarily published online.

Sub-watershed and sub-stream delineation based on the drainage direction and a gridded stream network.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of the drainage direction raster (generated with r.watershed) |
| name | string | yes |  |  | Name of the stream network raster |
| name | string | no |  | GISDBASE/folder_structure | Provide the full folder path and name where the sub-watersheds and sub-streams should be stored |
| cpu | double | no |  | 1 | Number of CPUs used for the parallel computation |

## Documentation found in the project

<!-- source: r.stream.watersheds.html -->

## DESCRIPTION

Delineate the upstream contributing area ('sub-watershed') and stream sections ('sub-stream') for each grid cell of a stream network.

## REFERENCES

Sami Domisch, Giuseppe Amatulli, Walter Jetz (2015): *Near-global freshwater-specific environmental variables for biodiversity analyses in 1 km resolution*, Scientific Data 2, 150073, [DOI:10.1038/sdata.2015.73](https://dx.doi.org/10.1038/sdata.2015.73)

## AUTHORS

Giuseppe Amatulli  
Sami Domisch

<!-- source: r.stream.watersheds.md -->

## DESCRIPTION

Delineate the upstream contributing area ('sub-watershed') and stream
sections ('sub-stream') for each grid cell of a stream network.

## REFERENCES

Sami Domisch, Giuseppe Amatulli, Walter Jetz (2015): *Near-global
freshwater-specific environmental variables for biodiversity analyses in
1 km resolution*, Scientific Data 2, 150073,
[DOI:10.1038/sdata.2015.73](https://dx.doi.org/10.1038/sdata.2015.73)

## AUTHORS

Giuseppe Amatulli  
Sami Domisch

