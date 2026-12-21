# t.rast.univar.openmp

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.rast.univar.openmp`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

(no description found in sources)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| percentile |  |  |  | 90 | Percentile to calculate (requires extended statistics flag) |

## Source map

- `db.c`: `resolve_database_name@38`, `open_tgis_driver@61`, `mapset_of_id@99`, `lookup_raster_register@112`, `strds_free_maps@266`
- `main.c`: `set_params@34`, `open_raster@91`, `main@101`
- `print.c`: `percentile_label@22`
- `sort.c`: `downheap_int@23`, `downheap_float@47`, `downheap_double@71`, `heapsort_int@95`, `heapsort_float@117`, `heapsort_double@139`
- `stats.c`: `kahan_sum@53`, `create_univar_stat_struct@62`, `free_univar_stat_struct@92`
- `tests/conftest.py`: `space_time_raster_dataset@12`
- `tests/t_rast_univar_openmp_test.py`: `assert_close@10`, `test_plain_output_matches_t_rast_univar@32`, `test_zonal_output_matches_t_rast_univar@51`, `test_json_output_matches_t_rast_univar@72`, `test_where_clause_matches_t_rast_univar@95`, `test_reports_all_registered_maps@112`, `test_zones_and_rast_region_are_mutually_exclusive@125`

## Documentation found in the project

<!-- source: t.rast.univar.openmp.html -->

## DESCRIPTION

*t.rast.univar.openmp* calculates univariate statistics from the non-null cells for each registered raster map of a space time raster dataset. It computes the same statistics as *[t.rast.univar](t.rast.univar.html)*, but as a single compiled C program instead of a Python script that shells out to *r.univar* once per map.

*t.rast.univar* processes maps with a `multiprocessing.Pool` of **nprocs** worker processes, each running its own *r.univar* subprocess on one map at a time. *t.rast.univar.openmp* instead runs one process for the whole STRDS: it reads the list of registered maps directly from the temporal SQLite database (via GRASS's dbmi C library, bypassing grass.temporal), then processes maps one at a time, splitting each map's rows across **nprocs** OpenMP threads. The per-map statistics pass is adapted from *r.univar*'s own C implementation, so the numbers it produces are the same, down to the same Kahan-summation approach for floating-point sums (small differences may appear in the last one or two significant digits between runs, or against *t.rast.univar*, because OpenMP threads can sum row groups in a different order each run; this is normal floating-point behavior, not a bug, and *r.univar* itself is subject to it too).

The two strategies favor different datasets, for the same reason as *t.rast.univar.openmp*'s earlier Python-wrapper prototype:

- Many maps, each small: *t.rast.univar*'s multiprocessing usually wins, since whole maps are processed independently and concurrently.
- Few maps, each large: *t.rast.univar.openmp* usually wins, since it avoids repeated subprocess and interpreter startup and lets all threads cooperate on a single map's rows.

Because maps are processed one at a time, the **-r** flag (use each map's own region instead of the current computational region) is fully supported: only one region is active at any time, so there is no risk of one thread reading a map under another map's region. **-r** and **zones** cannot be combined, the same restriction *r.univar* itself applies (the zoning raster is read once, under one fixed region, for all maps).

By default it returns the name of the map, the semantic label of the map, the start and end date of the map and the following values: mean, minimum and maximum value, mean_of_abs, standard deviation, variance, coeff_var, number of null cells, total number of cells.

Using the *e* flag it can calculate also extended statistics: first quartile, median value, third quartile and percentile 90.

If a *zones* raster map is provided, statistics are computed for each zone (category) in that input raster map. The *zones* option does not support space time raster datasets (STRDS) but only a single, static raster map.

## LIMITATIONS

This module reads the temporal database directly, in C, rather than through grass.temporal, which is normally the only interface to it. To keep that scope manageable, two things *t.rast.univar* supports are intentionally **not** supported here:

- Only the **sqlite** temporal database driver is supported. STRDS connected through the PostgreSQL driver are rejected with an error; use *t.rast.univar* for those.
- Only STRDS with **absolute** time are supported. STRDS with relative time are rejected with an error; use *t.rast.univar* for those.
- The **region_relation** option (filtering registered maps by their spatial relation to the current region) is not available.

## EXAMPLE

Obtain the univariate statistics for the raster space time dataset "nc_lst_daily", using up to 4 OpenMP threads per map:

<div class="code">

    t.rast.univar.openmp -e input=nc_lst_daily nprocs=4

</div>

## SEE ALSO

*[t.rast.univar](t.rast.univar.html), [t.create](t.create.html), [t.info](t.info.html), [r.univar](r.univar.html)*

## AUTHORS

Yann Chemin; the per-map statistics pass is adapted from *r.univar* (Hamish Bowman, University of Otago, New Zealand; extended stats, Martin Landa; zonal stats, Markus Metz; OpenMP support, Soeren Gebbert and contributors).  
*t.rast.univar* itself: Sören Gebbert, Thünen Institute of Climate-Smart Agriculture; Stefan Blumentrath (support for zones, parallel processing, and spatial relations).

<!-- source: t.rast.univar.openmp.md -->

## DESCRIPTION

*t.rast.univar.openmp* calculates univariate statistics from the non-null
cells for each registered raster map of a space time raster dataset. It
computes the same statistics as
*[t.rast.univar](t.rast.univar.md)*, but as a single compiled C program
instead of a Python script that shells out to *r.univar* once per map.

*t.rast.univar* processes maps with a `multiprocessing.Pool` of **nprocs**
worker processes, each running its own *r.univar* subprocess on one map at
a time. *t.rast.univar.openmp* instead runs one process for the whole
STRDS: it reads the list of registered maps directly from the temporal
SQLite database (via GRASS's dbmi C library, bypassing grass.temporal),
then processes maps one at a time, splitting each map's rows across
**nprocs** OpenMP threads. The per-map statistics pass is adapted from
*r.univar*'s own C implementation, so the numbers it produces are the
same, down to the same Kahan-summation approach for floating-point
sums (small differences may appear in the last one or two significant
digits between runs, or against *t.rast.univar*, because OpenMP threads
can sum row groups in a different order each run; this is normal
floating-point behavior, not a bug, and *r.univar* itself is subject to
it too).

The two strategies favor different datasets, for the same reason as
*t.rast.univar.openmp*'s earlier Python-wrapper prototype:

- Many maps, each small: *t.rast.univar*'s multiprocessing usually wins,
  since whole maps are processed independently and concurrently.
- Few maps, each large: *t.rast.univar.openmp* usually wins, since it
  avoids repeated subprocess and interpreter startup and lets all threads
  cooperate on a single map's rows.

Because maps are processed one at a time, the **-r** flag (use each map's
own region instead of the current computational region) is fully
supported: only one region is active at any time, so there is no risk of
one thread reading a map under another map's region. **-r** and
**zones** cannot be combined, the same restriction *r.univar* itself
applies (the zoning raster is read once, under one fixed region, for all
maps).

By default it returns the name of the map, the semantic label of the
map, the start and end date of the map and the following values: mean,
minimum and maximum value, mean_of_abs, standard deviation, variance,
coeff_var, number of null cells, total number of cells.

Using the *e* flag it can calculate also extended statistics: first
quartile, median value, third quartile and percentile 90.

If a *zones* raster map is provided, statistics are computed for each
zone (category) in that input raster map. The *zones* option does not
support space time raster datasets (STRDS) but only a single, static
raster map.

## LIMITATIONS

This module reads the temporal database directly, in C, rather than
through grass.temporal, which is normally the only interface to it. To
keep that scope manageable, two things *t.rast.univar* supports are
intentionally **not** supported here:

- Only the **sqlite** temporal database driver is supported. STRDS
  connected through the PostgreSQL driver are rejected with an error;
  use *t.rast.univar* for those.
- Only STRDS with **absolute** time are supported. STRDS with relative
  time are rejected with an error; use *t.rast.univar* for those.
- The **region_relation** option (filtering registered maps by their
  spatial relation to the current region) is not available.

## EXAMPLE

Obtain the univariate statistics for the raster space time dataset
"nc_lst_daily", using up to 4 OpenMP threads per map:

```sh
t.rast.univar.openmp -e input=nc_lst_daily nprocs=4
```

## SEE ALSO

*[t.rast.univar](t.rast.univar.md), [t.create](t.create.md),
[t.info](t.info.md), [r.univar](r.univar.md)*

## AUTHORS

Yann Chemin; the per-map statistics pass is adapted from *r.univar*
(Hamish Bowman, University of Otago, New Zealand; extended stats, Martin
Landa; zonal stats, Markus Metz; OpenMP support, Soeren Gebbert and
contributors). *t.rast.univar* itself: Sören Gebbert, Thünen Institute of
Climate-Smart Agriculture; Stefan Blumentrath (support for zones,
parallel processing, and spatial relations).

