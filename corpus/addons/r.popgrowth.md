# r.popgrowth

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.popgrowth`
> **Language**: make, python. Entry point: `r.popgrowth.py`.
> **Status**: local source; not necessarily published online.

Set of population models (fisheries science)

## Interface (from parser directives / C definitions)

Flags:

- `-i` Calculate models with rounded integer values

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| n_initial | string | yes |  |  | Map of number of individuals per cell at time t0 (initial population size) |
| timesteps | integer | yes |  | 1 | Number of time steps |
| name | string | no | no |  | Name for exponential model output map |
| r_exp_value | double | no | no |  | Cell-specific fixed value of intrinsic rate of increase, log(finite rate of increase, lambda) |
| r_exp_map | string | no | no |  | Map of cell-specific intrinsic rate of increase, log(finite rate of increase, lambda) |
| name | string | no | no |  | Name for Ricker model output map |
| k_value | integer | no |  |  | Fixed value of carrying capacity of the environment (per cell) |
| k_map | string | no |  |  | Map of carrying capacity of the environment (per cell) |
| r_rick_value | double | no | no |  | Cell-specific fixed value of intrinsic rate of increase (Ricker) |
| r_rick_map |  | no | no |  | Map of cell-specific intrinsic rate of increase (Ricker) |
| population_patches | string | no |  |  | Optional raster map of patches of single populations. If provided, growth models are calculated based on these patches (patch-averaged r and cumulated k). |
| seed | integer | no | no |  | fixed seed for random rounding |

## Source map

- `r.popgrowth.py`: `cleanup@137`, `main@156`

## Documentation found in the project

<!-- source: r.popgrowth.html -->

## DESCRIPTION

*r.popgrow* calculates classical models of population growths. The module creates a new raster map of population size (abundance) after a specified number of time steps based on an intial populations size (input raster).

Available models for populations growth: Exponential growth and the Ricker model.

## EXAMPLES

TBD.

## SEE ALSO

## AUTHOR

Johannes Radinger  
*Leibniz-Institute of Freshwater Ecology and Inland Fisheries (IGB)  
Berlin, Germany*

<!-- source: r.popgrowth.md -->

## DESCRIPTION

*r.popgrow* calculates classical models of population growths. The
module creates a new raster map of population size (abundance) after a
specified number of time steps based on an intial populations size
(input raster).

Available models for populations growth: Exponential growth and the
Ricker model.

## EXAMPLES

TBD.

## SEE ALSO

## AUTHOR

Johannes Radinger  
*Leibniz-Institute of Freshwater Ecology and Inland Fisheries (IGB)  
Berlin, Germany*

