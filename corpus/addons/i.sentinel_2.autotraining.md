# i.sentinel_2.autotraining

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_2`
> **Language**: make, python. Entry point: `i.sentinel_2.autotraining/i.sentinel_2.autotraining.py`.
> **Status**: local source; also in grass-addons (online).

Automatically generates training data from input bands and indices a reference classification and treecover map. Creates classes water, low vegetation, forest, bare soil and built-up.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| ndvi | string | yes | no |  | Input NDVI raster map |
| ndwi | string | yes | no |  | Input NDWI raster map |
| ndbi | string | yes | no |  | Input NDBI raster map |
| bsi | string | no | no |  | Input BSI raster map |
| ref_classification_probav | string | yes | no |  | Input reference probav classification map |
| ref_treecover_fraction_probav | string | yes | no |  | Input reference probav treecover fraction map |
| ref_classification_gong | string | no | no |  | Input reference gong et al. classification map |
| ref_ghs_built | string | yes | no |  | Input reference global human settlement builtup map (GHS-BUILT) |
| percentage_threshold | double | no | no | 0.1 | Minimum percentage of area potential training data of a class has to cover to be included in the classification |
| output_vector |  |  |  |  | Output vector map with training data points. Class information will be stored in columns str_column and int_column |
| output_raster |  |  |  |  | Output raster map with potential training areas |
| str_column | string | no | no | lulc_class_str | Name of the string column in output_vector to store class information |
| int_column | string | no | no | lulc_class_int | Name of the integer column in output_vector to store class information |
| npoints | integer | yes |  | 10000 | Number of sampling points per class in the output vector map |

## Source map

- `i.sentinel_2.autotraining/i.sentinel_2.autotraining.py`: `cleanup@154`, `test_percentage@169`, `get_percentile@178`, `get_or_string@194`, `main@199`
- `i.sentinel_2.ndvidiff/i.sentinel_2.ndvidiff.py`: `cleanup@174`, `main@189`
- `i.sentinel_2.parallel.index/i.sentinel_2.parallel.index.py`: `cleanup@94`, `main@103`
- `i.sentinel_2.sen2cor/i.sentinel_2.sen2cor.py`: `cleanup@111`, `main@139`

