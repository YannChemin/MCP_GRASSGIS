# v.divide.training_validation

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.divide.training_validation`
> **Language**: make, python, shell. Entry point: `v.divide.training_validation.py`.
> **Status**: local source; not necessarily published online.

divides data into training and validation data.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| training |  |  |  |  |  |
| validation |  |  |  |  |  |
| training_percent | integer | no |  | 30 | Percent of data which should be selected as training data |

## Source map

- `v.divide.training_validation.py`: `cleanup@56`, `extract_data@69`, `main@105`

## Documentation found in the project

<!-- source: v.divide.training_validation.html -->

## DESCRIPTION

*v.divide.training_validation* divides data into training and validation data.

## EXAMPLES

<div class="code">

    v.divide.training_validation in=classpoints column=lulc_int training=trainingpoints validation=validationpoints training_percent=30

</div>

## AUTHORS

Anika Bettge (main development) and Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: v.divide.training_validation.md -->

## DESCRIPTION

*v.divide.training_validation* divides data into training and validation
data.

## EXAMPLES

```sh
v.divide.training_validation in=classpoints column=lulc_int training=trainingpoints validation=validationpoints training_percent=30
```

## AUTHORS

Anika Bettge (main development) and Guido Riembauer,
[mundialis](https://www.mundialis.de/), Germany

