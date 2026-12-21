# i.sentinel_2.ndvidiff

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_2`
> **Language**: make, python. Entry point: `i.sentinel_2.ndvidiff/i.sentinel_2.ndvidiff.py`.
> **Status**: local source; also in grass-addons (online).

Calculates NDVI difference maps from Sentinel-2 data.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Run cloud masking (and mosaicking) using t.rast.mosaic/i.sentinel.mask

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_dir_first |  | yes |  |  | Input directory that holds imagery from the first time interval |
| input_dir_second |  | yes |  |  | Input directory that holds imagery from the second time interval |
| aoi |  | yes |  |  | Vector map that holds AOI area/s |
| ndvi_loss_map_vect |  | no |  |  | Output vector map that contains areas of NDVI loss |
| ndvi_loss_map_rast |  | no |  |  | Output raster map that contains areas of NDVI loss (intermediate result) |
| ndvi_diff_map |  | no |  |  | Output raster map that contains the NDVI difference map (intermediate result) |
| ndvi_map_first |  | no |  |  | NDVI raster map of the first time interval (intermediate result) |
| ndvi_map_second |  | no |  |  | NDVI raster map of the second time interval (intermediate result) |
| rgbi_basename | string | no |  |  | Basename to save aggregated RGBI-groups |
| output_dir | string | no | no |  | Output directory to write result files (RGBI/ndvi/loss rasters & vectors) |
| ndvi_diff_threshold | double | no | no |  | threshold to apply to NDVI difference map. If none is given, the threshold is calculated from the NDVI diff map using thr=Q1-1.5*(Q3-Q1) |
| relevant_min_ndvi | double | no | no |  | delimit identification of NDVI loss areas to pixels with an NDVI value of at least <relevant_min_ndvi> in the first time interval |
| nprocs | integer | no | no | 1 | Number of parallel processes to use |
| offset | integer | no |  |  | Offset to add to the Sentinel bands to due to specific processing baseline (e.g. -1000) |
| cloud_shadow_buffer | integer | no |  | 5 | Buffer in pixels to account for inacurracies in cloud/shadow masks |
| min_size | integer | no |  |  | Minimum size of detected ndvi loss areas (in map units) |
| aggregation_method | string | yes |  | minimum | temporal aggregation method used in t.rast.mosaic |

## Source map

- `i.sentinel_2.autotraining/i.sentinel_2.autotraining.py`: `cleanup@154`, `test_percentage@169`, `get_percentile@178`, `get_or_string@194`, `main@199`
- `i.sentinel_2.ndvidiff/i.sentinel_2.ndvidiff.py`: `cleanup@174`, `main@189`
- `i.sentinel_2.parallel.index/i.sentinel_2.parallel.index.py`: `cleanup@94`, `main@103`
- `i.sentinel_2.sen2cor/i.sentinel_2.sen2cor.py`: `cleanup@111`, `main@139`

