# i.pr.features

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.features`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module to process training data for feature extration. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| training |  |  |  |  |  |
| features |  |  |  |  | Name of the output file containing the features. |
| normalize |  |  |  |  | Numbers of the layers to be normalized. |
| mean |  |  |  |  | Numbers of the layers on which to compute the mean value. |
| variance |  |  |  |  | Numbers of the layers on which to compute the variance. |
| prin_comp |  |  |  |  | Numbers of the layers on which to compute the principal components. |
| class_pc |  |  |  |  | Classes of the data to be used for computing the principal  |
| standardize |  |  |  |  | Numbers of features to be standardize.\n\t\tWARNING:  |

## Source map

- `main.c`: `main@27`

