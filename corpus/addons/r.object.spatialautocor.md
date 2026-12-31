# r.object.spatialautocor

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.object.spatialautocor`
> **Language**: make, python. Entry point: `r.object.spatialautocor.py`.
> **Status**: local source; not necessarily published online.

Spatial autocorrelation of raster objects

## Interface (from parser directives / C definitions)

Flags:

- `-d` Also take into account diagonal neighbors

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| object_map |  | yes |  |  | Raster input map with objects |
| variable_map |  | yes |  |  | Raster input map with variable |
| method | string | yes | no |  | Method for spatial autocorrelation |

## Source map

- `r.object.spatialautocor.py`: `check_progs@65`, `get_nb_matrix@78`, `get_autocorrelation@107`, `main@165`

## Documentation found in the project

<!-- source: r.object.spatialautocor.html -->

## DESCRIPTION

*r.object.spatialautocor* calculates global spatial autocorrelation of the raster objects in the *object_map* based on the values in the *variable_map*. The user can choose between Moran's I or Geary's G indicator using the *method* parameter.

At this stage, neighborhood is simply defined by an adjancy matrix. The user can choose whether to also accept diagonal neighborhood by setting the *-d* flag.

## NOTES

The module depends on the addon [r.neighborhoodmatrix](r.neighborhoodmatrix.html) which needs to be installed.

## EXAMPLE

Calculate the spatial autocorrelation of altitude in the elevation map using individual patches in the landclass96 (North Carolina sample dataset) as objects:

<div class="code">

    g.region raster=elevation
    r.clump landclass96 output=objects
    r.object.spatialautocor ob=objects var=elevation method=moran
    r.object.spatialautocor ob=objects var=elevation method=geary

</div>

## REFERENCES

Moran, P.A.P., 1950. Notes on Continuous Stochastic Phenomena. Biometrika 37, 17-23. <https://dx.doi.org/10.2307%2F2332142>  
  
Geary, R.C., 1954. The Contiguity Ratio and Statistical Mapping. The Incorporated Statistician 5, 115. <https://dx.doi.org/10.2307%2F2986645>

## SEE ALSO

[r.neighborhoodmatrix](r.neighborhoodmatrix.html)  

## AUTHOR

Moritz Lennert

<!-- source: r.object.spatialautocor.md -->

## DESCRIPTION

*r.object.spatialautocor* calculates global spatial autocorrelation of
the raster objects in the *object\_map* based on the values in the
*variable\_map*. The user can choose between Moran's I or Geary's G
indicator using the *method* parameter.

At this stage, neighborhood is simply defined by an adjancy matrix. The
user can choose whether to also accept diagonal neighborhood by setting
the *-d* flag.

## NOTES

The module depends on the addon
[r.neighborhoodmatrix](r.neighborhoodmatrix.md) which needs to be
installed.

## EXAMPLE

Calculate the spatial autocorrelation of altitude in the elevation map
using individual patches in the landclass96 (North Carolina sample
dataset) as objects:

```sh
g.region raster=elevation
r.clump landclass96 output=objects
r.object.spatialautocor ob=objects var=elevation method=moran
r.object.spatialautocor ob=objects var=elevation method=geary
```

## REFERENCES

Moran, P.A.P., 1950. Notes on Continuous Stochastic Phenomena.
Biometrika 37, 17-23. <https://dx.doi.org/10.2307%2F2332142>  
  
Geary, R.C., 1954. The Contiguity Ratio and Statistical Mapping. The
Incorporated Statistician 5, 115. <https://dx.doi.org/10.2307%2F2986645>

## SEE ALSO

[r.neighborhoodmatrix](r.neighborhoodmatrix.md)  

## AUTHOR

Moritz Lennert

