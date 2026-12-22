# r.learn.parallel.predict

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.learn.predict.parallel/r.learn.parallel.predict`
> **Language**: make, python. Entry point: `r.learn.parallel.predict.py`.
> **Status**: local source; not necessarily published online.

Applies a classification model in parallel using r.learn.predict.

## Interface (from parser directives / C definitions)

Flags:

- `-p` A raster layer is created for each class. For the case of a binary classification, only the positive (maximum) class is output
- `-z` Only predict class probabilities
- `-v` Create a VRT (Virtual Raster) as output

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| group |  | yes | no |  | GRASS imagery group of raster maps representing feature variables to be used in the machine learning model |
| load_model |  | yes |  |  | File representing pickled scikit-learn estimator model |
| output |  | yes |  |  | Raster layer name to store result from classification or regression model. The name will also used as a perfix if class probabilities or intermediate of cross-validation results are ordered as maps. |
| chunksize | integer |  |  | 100000 | Number of pixels to pass to the prediction method. GRASS GIS reads raster by-row so chunksize is rounded down based on the number of columns |
| rows,columns | integer | no | no |  | Number of rows and columns in grid |

## Source map

- `r.learn.parallel.predict.py`: `cleanup@112`, `set_test_nprocs@126`, `main@142`

## Documentation found in the project

<!-- source: r.learn.parallel.predict.html -->

## DESCRIPTION

*r.learn.parallel.predict* applies the classification model in parallel using *r.learn.predict*.

## SEE ALSO

*[r.learn.predict](r.learn.predict.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.learn.parallel.predict.md -->

## DESCRIPTION

*r.learn.parallel.predict* applies the classification model in parallel
using *r.learn.predict*.

## SEE ALSO

*[r.learn.predict](r.learn.predict.md)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

