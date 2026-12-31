# r.stream.variables

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.stream.variables`
> **Language**: make, shell. Entry point: `r.stream.variables.sh`.
> **Status**: local source; not necessarily published online.

Calculation of contiguous stream-specific variables that account for the upstream environment (based on r.stream.watersheds).

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of raster to be converted into a stream-specific variable |
| string | string | yes | no |  | Area of aggregation: across the sub-watersheds or only across sub-streams |
| name | string | no |  | GISDBASE/folder_structure | Provide the full folder path (same as for r.stream.watersheds) |
| name | string | no |  | GISDBASE/stream-specific_variables | Provide the full folder path for the output stream-specific variable |
| method | string | yes | yes |  | upstream cells numbers, minimum, maximum, range, mean, standard deviation, coefficient of variation, sum. Output datatype is Int32 |
| value | double | no |  | 1 | Provide it e.g. if input raster values are between -1 and 1, use scale=1000 to inicrease the number of decimals - all outputs will be rounded to integers |
| cpu | double | no |  | 1 | Number of CPUs used for the parallel computation |

## Documentation found in the project

<!-- source: r.stream.variables.html -->

## DESCRIPTION

Calculation of contiguous stream-specific variables that account for the upstream environment (based on r.stream.watersheds).

## REFERENCES

Sami Domisch, Giuseppe Amatulli, Walter Jetz (2015): *Near-global freshwater-specific environmental variables for biodiversity analyses in 1 km resolution*, Scientific Data 2, 150073, [DOI:10.1038/sdata.2015.73](https://dx.doi.org/10.1038/sdata.2015.73)

## AUTHORS

Giuseppe Amatulli  
Sami Domisch

<!-- source: r.stream.variables.md -->

## DESCRIPTION

Calculation of contiguous stream-specific variables that account for the
upstream environment (based on r.stream.watersheds).

## REFERENCES

Sami Domisch, Giuseppe Amatulli, Walter Jetz (2015): *Near-global
freshwater-specific environmental variables for biodiversity analyses in
1 km resolution*, Scientific Data 2, 150073,
[DOI:10.1038/sdata.2015.73](https://dx.doi.org/10.1038/sdata.2015.73)

## AUTHORS

Giuseppe Amatulli  
Sami Domisch

