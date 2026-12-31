# i.pr.statistics

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.statistics`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module to calculate feature statistics. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| features |  |  |  |  | Input file containing the features (output of i.pr_features). |
| layer |  |  |  | 1 | Number of the layer to be analized (concerning with  |
| npc |  |  |  |  | Number of principal components to be analized.\n\t\tIf this number is  |
| corr |  |  |  |  | Index of columns to compute correlation. |

## Source map

- `cell.c`: `Dcell@25`
- `main.c`: `main@36`, `pearsn@485`, `erfcc@520`

