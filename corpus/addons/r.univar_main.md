# r.univar_main

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.univar2`
> **Language**: c, make. Entry point: `r.univar_main.c`.
> **Status**: local source; not necessarily published online.

Calculates univariate statistics from the 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| percentile |  |  |  | 90 | Percentile to calculate (requires extended statistics flag) |
| tolerance |  |  |  | 0.5 | Tolerance to consider float number equal  |

## Source map

- `r.univar_main.c`: `set_params@29`, `init_zones@94`, `main@136`, `open_raster@263`, `univar_stat_with_percentiles@278`
- `sort.c`: `downheap_int@21`, `downheap_float@44`, `downheap_double@68`, `heapsort_int@92`, `heapsort_float@113`, `heapsort_double@135`
- `stats.c`: `create_univar_stat_struct@24`, `free_univar_stat_struct@85`, `factorial@97`, `num_combinations@106`, `index_combinations@111`, `stats_extend@172`, `stats_general@203`, `compute_stats@238`, `print_cols_table@271`, `print_row@330`, `print_stats_table@388`

