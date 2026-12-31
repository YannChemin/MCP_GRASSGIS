# i.pr.classify

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.classify`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module to classify raster map based on model defined in i.pr.* 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_map |  |  |  |  | Input raster maps to be classified.\n\t\tIt is required a number of  |
| model |  |  |  |  | Input file containing the model (output of i .pr_model).\n\t\tIf the  |
| output_map |  |  |  |  | Name of the output raster map conaining the resulting classification. |

## Source map

- `main.c`: `main@29`

