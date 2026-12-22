# r.import.probav_lc

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.import.probav_lc`
> **Language**: make, python. Entry point: `r.import.probav_lc.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports PROBA-V land cover raster maps from https://zenodo.org/record/3939050.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| bare_coverfraction_output |  | no |  |  | Output raster map name for bare cover fraction map |
| builtup_coverfraction_output |  | no |  |  | Output raster map name for built-up cover fraction map |
| crops_coverfraction_output |  | no |  |  | Output raster map name for crops cover fraction map |
| change_confidence_output |  | no |  |  | Output raster map name for change confidence map |
| data_density_indicator_output |  | no |  |  | Output raster map name for data density indicator map |
| discrete_classification_output |  | no |  |  | Output raster map name for discrete classification map |
| discrete_classification_proba_output |  | no |  |  | Output raster map name for discrete classification proba map |
| forest_type_output |  | no |  |  | Output raster map name for forest type map |
| grass_coverfraction_output |  | no |  |  | Output raster map name for grass cover fraction map |
| moss_lichen_coverfraction_output |  | no |  |  | Output raster map name for moss lichen cover fraction map |
| permanent_water_coverfraction_output |  | no |  |  | Output raster map name for permanent water cover fraction map |
| seasonal_water_coverfraction_output |  | no |  |  | Output raster map name for seasonal water cover fraction map |
| shrub_coverfraction_output |  | no |  |  | Output raster map name for shrub cover fraction map |
| snow_coverfraction_output |  | no |  |  | Output raster map name for snow cover fraction map |
| tree_coverfraction_output |  | no |  |  | Output raster map name for tree cover fraction map |
| directory |  | no | no |  | Directory path where to download the data. If not set the data will downloaded to temporary directory and removed after the import. |
| year |  | yes | no | 2019 | Year of the data |

## Source map

- `r.import.probav_lc.py`: `cleanup@172`, `categories_for_discrete_classification@187`, `get_filenames@229`, `main@295`

## Documentation found in the project

<!-- source: r.import.probav_lc.html -->

## DESCRIPTION

*r.import.probav_lc* is a GRASS Addon that downloads and imports PROBA-V land cover raster maps from [Copernicus Global Land Service: Land Cover 100m: collection 3: epoch 2019: Globe](https://zenodo.org/record/3939050) for the current region.

The land cover maps of the years 2015 to 2019 are supported.

To avoid multiple downloads of the data, the user can specify a **directory** where the data should be saved. If no **directory** is specified, the data will be deleted after the import.

## REQUIREMENTS

### wget from Python3

<div class="code">

    pip3 install wget

</div>

### zenodo_get from Python3

<div class="code">

    pip3 install zenodo_get

</div>

## EXAMPLES

### Import 100m PROBA-V discrete classification and tree cover fraction map

<div class="code">

    r.import.probav_lc directory=probaV year=2019 \
      discrete_classification_output=discrete_classification_map \
      tree_coverfraction_output=tree_coverfraction_map

</div>

## SEE ALSO

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.import.probav_lc.md -->

## DESCRIPTION

*r.import.probav_lc* is a GRASS Addon that downloads and imports PROBA-V
land cover raster maps from [Copernicus Global Land Service: Land Cover
100m: collection 3: epoch 2019:
Globe](https://zenodo.org/record/3939050) for the current region.

The land cover maps of the years 2015 to 2019 are supported.

To avoid multiple downloads of the data, the user can specify a
**directory** where the data should be saved. If no **directory** is
specified, the data will be deleted after the import.

## REQUIREMENTS

### wget from Python3

```sh
pip3 install wget
```

### zenodo_get from Python3

```sh
pip3 install zenodo_get
```

## EXAMPLES

### Import 100m PROBA-V discrete classification and tree cover fraction map

```sh
r.import.probav_lc directory=probaV year=2019 \
  discrete_classification_output=discrete_classification_map \
  tree_coverfraction_output=tree_coverfraction_map
```

## SEE ALSO

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

