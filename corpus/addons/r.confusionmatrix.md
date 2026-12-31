# r.confusionmatrix

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.confusionmatrix`
> **Language**: make, python. Entry point: `r.confusionmatrix.py`.
> **Status**: local source; not necessarily published online.

Calculates a confusion matrix and accuracies for a given classification using r.kappa.

## Interface (from parser directives / C definitions)

Flags:

- `-d` Description of the accuracies
- `-m` Print output as a matrix

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| classification |  | no |  |  | Name of raster map containing classification result |
| raster_reference |  | no |  |  | Name of raster map containing reference classes |
| vector_reference |  | no |  |  | Name of vector map containing reference classes |
| column |  | no |  |  | Name of column in the vector map containing reference classes |
| name | string | no | no |  | Name of column used as raster category labels |
| csvfile |  | no |  |  | If not given write to standard output |

## Source map

- `r.confusionmatrix.py`: `cleanup@89`, `print_descriptions@96`, `set_reference@157`, `get_r_kappa@190`, `convert_output@234`, `main@289`

## Documentation found in the project

<!-- source: r.confusionmatrix.html -->

## DESCRIPTION

*r.confusionmatrix* calculates the confusion matrix, overall, user and producer accuracies, the omission and commission errors and the Kappa coefficient of classification result using *r.kappa*.

## NOTES

The reference can be a raster map **raster_reference** or a vector map **vector_reference** with a **column** containing the class labels as integer numbers.

In case of vector reference, this map is rasterized according to the extent and resolution of the **classification** raster map.

## EXAMPLE

Compute the confusion matrix as a CSV file including description of the accuracies:

<div class="code">

    r.confusionmatrix classification=classified raster_reference=trainingmap csvfile=test.csv -d

</div>

## SEE ALSO

*[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html)*

## AUTHOR

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: r.confusionmatrix.md -->

## DESCRIPTION

*r.confusionmatrix* calculates the confusion matrix, overall, user and
producer accuracies, the omission and commission errors and the Kappa
coefficient of classification result using *r.kappa*.

## NOTES

The reference can be a raster map **raster\_reference** or a vector map
**vector\_reference** with a **column** containing the class labels as
integer numbers.

In case of vector reference, this map is rasterized according to the
extent and resolution of the **classification** raster map.

## EXAMPLE

Compute the confusion matrix as a CSV file including description of the
accuracies:

```sh
r.confusionmatrix classification=classified raster_reference=trainingmap csvfile=test.csv -d
```

## SEE ALSO

*[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html)*

## AUTHOR

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

