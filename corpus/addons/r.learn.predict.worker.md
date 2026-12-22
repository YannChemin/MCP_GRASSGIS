# r.learn.predict.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.learn.predict.parallel/r.learn.predict.worker`
> **Language**: make, python. Entry point: `r.learn.predict.worker.py`.
> **Status**: local source; not necessarily published online.

Applies a classification model to a region. It is called in parallel by r.learn.parallel.predict.

## Interface (from parser directives / C definitions)

Flags:

- `-p` A raster layer is created for each class. For the case of a binary classification, only the positive (maximum) class is output
- `-z` Only predict class probabilities

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| group |  | yes | no |  | GRASS imagery group of raster maps representing feature variables to be used in the machine learning model |
| load_model |  | yes |  |  | File representing pickled scikit-learn estimator model |
| output |  | yes |  |  | Raster layer name to store result from classification or regression model. The name will also used as a perfix if class probabilities or intermediate of cross-validation results are ordered as maps. |
| chunksize | integer |  |  | 100000 | Number of pixels to pass to the prediction method. GRASS GIS reads raster by-row so chunksize is rounded down based on the number of columns |
| name | string | yes | no |  | Name of mapset to create |
| area |  |  |  |  | Input vector map to set the region with a where condition |
| where |  | yes | no |  | Where condition to set the region to the area |
| value | string | no | no |  | North-south 2D grid resolution |
| value | string | no | no |  | East-west 2D grid resolution |

## Source map

- `r.learn.predict.worker.py`: `main@129`

## Documentation found in the project

<!-- source: r.learn.predict.worker.html -->

## DESCRIPTION

*r.learn.predict.worker* applies classification model to a region. It is called in parallel by *r.learn.parallel.predict*.

## SEE ALSO

*[r.learn.parallel.predict](r.learn.parallel.predict.html), [r.learn.predict](r.learn.predict.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.learn.predict.worker.md -->

## DESCRIPTION

*r.learn.predict.worker* applies classification model to a region. It is
called in parallel by *r.learn.parallel.predict*.

## SEE ALSO

*[r.learn.parallel.predict](r.learn.parallel.predict.md),
[r.learn.predict](r.learn.predict.md)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

