# i.pr.features_extract

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.features_extract`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module for feature extraction. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| features |  |  |  |  | Input file containing the features (output of i.pr_features). |
| selected |  |  |  |  | File containing the results of the features selection  |
| nvar |  |  |  |  | Number of reordered variables to be extracted. |
| output |  |  |  |  | Optionally, creates output features files with output  |

## Source map

- `main.c`: `main@31`, `read_selection@156`

