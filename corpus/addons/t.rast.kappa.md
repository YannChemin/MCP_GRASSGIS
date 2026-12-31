# t.rast.kappa

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/temporal/t.rast.kappa`
> **Language**: make, python. Entry point: `t.rast.kappa.py`.
> **Status**: local source; not necessarily published online.

Calculate kappa parameter in a space time raster dataset

## Interface (from parser directives / C definitions)

Flags:

- `-k` Use r.kappa module instead SciKit-Learn Laboratory metrics.kappa
- `-l` Use memory swap
- `-p` Pixel by pixel analysis along different years

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  |  |
| weight | string | no | no |  | Specifies the weight matrix for the calculation |
| splittingday | string | no | no |  | Specifies the day to split the space time raster dataset in two groups, isotime format |

## Source map

- `t.rast.kappa.py`: `_load_skll@90`, `_split_maps@100`, `_kappa_pixel@136`, `_kappa_skll@166`, `_kappa_grass@202`, `main@206`

## Documentation found in the project

<!-- source: t.rast.kappa.html -->

## DESCRIPTION

The t.rast.kappa calculate kappa parameter in a space time raster dataset. It can calculate kappa values using two different algorithm, the one provided by [r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) and the one provided by [SciKit-Learn metrics](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) library

## EXAMPLE

### Using r.kappa as backend

In this example t.rast.kappa is using [r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) as backend, it return the results inside the */tmp*em\> directory into files with *mystrds* as prefix. *weight* option is not considered using [r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) as backend.

<div class="code">

            t.rast.kappa -k strds=mystrds output=/tmp/mystrds
        

</div>

### Using SciKit-Learn as backend, text as output

In this example t.rast.kappa is using <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html" target="_blank">SciKit-Learn metrics</a> library as backend, without *output* option, the module print the results to standard output

<div class="code">

            t.rast.kappa strds=mystrds where="start_time >= '1999-12-01' weight='linear'
        

</div>

### Using SciKit-Learn as backend, map as output

In this example t.rast.kappa is using <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html" target="_blank">SciKit-Learn metrics</a> library as backend, the output is a map with the kappa values calculated for each pixel. The *splittingday* option is required to split the space time raster dataset in two groups and analyze them; the two groups must have the same number of maps, otherwise and error will be reported.

<div class="code">

            t.rast.kappa -p strds=mystrds output=mykappa splittingday='2005-01-01'
        

</div>

## SEE ALSO

[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html)

## AUTHOR

Luca Delucchi, *Fondazione Edmund Mach*

<!-- source: t.rast.kappa.md -->

## DESCRIPTION

The t.rast.kappa calculate kappa parameter in a space time raster
dataset. It can calculate kappa values using two different algorithm,
the one provided by
[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) and
the one provided by [SciKit-Learn
metrics](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html)
library

## EXAMPLE

### Using r.kappa as backend

In this example t.rast.kappa is using
[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) as
backend, it return the results inside the */tmp*em\> directory into
files with *mystrds* as prefix. *weight* option is not considered using
[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) as
backend.

```sh
        t.rast.kappa -k strds=mystrds output=/tmp/mystrds
    
```

### Using SciKit-Learn as backend, text as output

In this example t.rast.kappa is using [SciKit-Learn
metrics](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html)
library as backend, without *output* option, the module print the
results to standard output

```sh
        t.rast.kappa strds=mystrds where="start_time >= '1999-12-01' weight='linear'
    
```

### Using SciKit-Learn as backend, map as output

In this example t.rast.kappa is using [SciKit-Learn
metrics](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html)
library as backend, the output is a map with the kappa values calculated
for each pixel. The *splittingday* option is required to split the space
time raster dataset in two groups and analyze them; the two groups must
have the same number of maps, otherwise and error will be reported.

```sh
        t.rast.kappa -p strds=mystrds output=mykappa splittingday='2005-01-01'
    
```

## SEE ALSO

[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html)

## AUTHOR

Luca Delucchi, *Fondazione Edmund Mach*

