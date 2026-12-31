# i.pr.subsets

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.subsets`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module to create features file for experiment using a features file 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| features |  |  |  |  | Input file containing the features (output of i.pr_features). |
| n_sets |  |  |  |  | Number of subsets (>=1). If you set n_sets=1 and select   |
| seed |  |  |  | 0 | Seed for the initialization (>=0), which specifies a starting  |

## Source map

- `main.c`: `main@29`
- `old/main_orig.c`: `main@9`
- `old/main_orig_2.c`: `main@9`

