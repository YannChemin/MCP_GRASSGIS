# i.sentinel_2.autotraining

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.sentinel_2/i.sentinel_2.autotraining`
> **Language**: make, python. Entry point: `i.sentinel_2.autotraining.py`.
> **Status**: local source; not necessarily published online.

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

- `i.sentinel_2.autotraining.py`: `cleanup@154`, `test_percentage@169`, `get_percentile@178`, `get_or_string@194`, `main@199`

## Documentation found in the project

<!-- source: i.sentinel_2.autotraining.html -->

## DESCRIPTION

*i.sentinel_2.autotraining* is a GRASS addon that automatically creates raster and vector training/validation data for further classification. It covers the classes water, low vegetation, forest, bare soil and built-up.

## EXAMPLE

<div class="code">

    i.sentinel_2.autotraining ndvi=ndvi ndwi=ndwi ndbi=ndbi bsi=bsi \
      ref_classification=PROBAV_classification_Borneo \
      ref_treecover_fraction=PROBA_V_100m_treecoverfraction \
      percentage_threshold=0.1 npoints=1000 output_vector=test_autotraining_vector \
      output_raster=test_autotraining_raster

</div>

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [r.sample.category](https://grass.osgeo.org/grass-stable/manuals/addons/r.sample.category.html)*

## AUTHOR

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: i.sentinel_2.autotraining.md -->

## DESCRIPTION

*i.sentinel_2.autotraining* is a GRASS addon that automatically creates
raster and vector training/validation data for further classification.
It covers the classes water, low vegetation, forest, bare soil and
built-up.

## EXAMPLE

```sh
i.sentinel_2.autotraining ndvi=ndvi ndwi=ndwi ndbi=ndbi bsi=bsi \
  ref_classification=PROBAV_classification_Borneo \
  ref_treecover_fraction=PROBA_V_100m_treecoverfraction \
  percentage_threshold=0.1 npoints=1000 output_vector=test_autotraining_vector \
  output_raster=test_autotraining_raster
```

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html),
[r.sample.category](https://grass.osgeo.org/grass-stable/manuals/addons/r.sample.category.html)*

## AUTHOR

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

