# v.stats

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.stats`
> **Language**: make, python. Entry point: `v.stats.py`.
> **Status**: local source; not necessarily published online.

Calculates vector statistics

## Interface (from parser directives / C definitions)

Flags:

- `-r` Read from existing CSV files

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| vector |  | yes |  |  | Name of input vector map |
| layer | integer | no | no | 1 | Vector layer |
| rasters |  | no | yes |  | Name of input raster maps |
| zones |  | no | no |  | Name of raster zones map |
| rprefix |  | no | yes |  | Raster prefixes |
| skipshape | string | no | yes | area_id | Skip shape columns |
| skipunivar | string | no | yes | label,all_cells,non_null_cells,null_cells,mean_of_abs,sum,sum_abs | Skip shape columns |
| shpcsv | string | no | no |  | CSV with the vector statistics of the shape |
| rstcsv | string | no | yes |  | CSV with the statistics of the raster maps |
| rstpercentile | integer | no | no | 90 | Raster percentile to use |
| newlayer | integer | no | no | 2 | New vector layer that will be add to the vector map |
| newlayername | string | no | no |  | New vector layer that will be add to the vector map |
| newtabname | string | no | no |  | New vector layer that will be add to the vector map |
| separator | string | no | no | ; | New vector layer that will be add to the vector map |
| nprocs | integer | no | no | 1 | Number of process that will be used |

## Source map

- `imp_csv.py`: `getrow@120`, `getcols@137`, `gettablecols@146`, `update_cols@157`
- `v.stats.py`: `main@157`
- `vstats.py`: `get_shp_csv@13`, `get_zones@22`, `get_rst_csv@35`

## Documentation found in the project

<!-- source: v.stats.html -->

## DESCRIPTION

The *v.stats* calculates vector statistics.

## AUTHOR

Pietro Zambelli (University of Trento)

<!-- source: v.stats.md -->

## DESCRIPTION

The *v.stats* calculates vector statistics.

## AUTHOR

Pietro Zambelli (University of Trento)

