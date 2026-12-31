# r.futures.potsurface

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.futures/r.futures.potsurface`
> **Language**: make, python. Entry point: `r.futures.potsurface.py`.
> **Status**: local source; not necessarily published online.

Module for computing development potential surface from CSV file created by r.futures.potential and predictors

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| subregions |  | yes |  |  | Raster map of subregions |

## Source map

- `r.futures.potsurface.py`: `main@47`

## Documentation found in the project

<!-- source: r.futures.potsurface.html -->

## DESCRIPTION

Module *r.futures.potsurface* is a support tool for computing development probability surface based on maps and coefficients selected by *[r.futures.potential](r.futures.potential.html)*. It computes the initial probability surface used in the patch growing algorithm in *[r.futures.pga](r.futures.pga.html)*. It is not necessary to use this module, however it is useful to inspect the potential surface to better understand the input data and how the predictors influence the probability. The values range from 0 (unlikely to be developed) to 1 (high probability of development).

The inputs are the output file from *[r.futures.potential](r.futures.potential.html)* and the name of the **subregions** raster map.

## EXAMPLES

<div class="code">

    r.futures.potsurface input=potential.csv subregions=counties output=pot_surface

</div>

![Illustration of a potential surface in 3D, with a raster of the developed cells (in red) and undeveloped cells (in green) draped onto the surface.](r_futures_potsurface.png)

Figure: We can visualize the potential surface in 3D and drape raster representing developed (red) and undeveloped (green) cells over it.

## SEE ALSO

[FUTURES](r.futures.html), *[r.futures.pga](r.futures.pga.html)*, *[r.futures.potential](r.futures.potential.html)*, *[r.futures.devpressure](r.futures.devpressure.html)*, *[r.futures.demand](r.futures.demand.html)*, *[r.futures.calib](r.futures.calib.html)*, *[r.sample.category](r.sample.category.html)*

## REFERENCES

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B., Cunniffe, N. J., & Shoemaker, D. A. (2013). [FUTURES: Multilevel Simulations of Emerging Urban-Rural Landscape Structure Using a Stochastic Patch-Growing Algorithm](https://doi.org/10.1080/00045608.2012.707591). Annals of the Association of American Geographers, 103(4), 785-807. DOI: 10.1080/00045608.2012.707591
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K. (2015). [Simulating urbanization scenarios reveals tradeoffs between conservation planning strategies](https://doi.org/10.1016/j.landurbplan.2014.11.011). Landscape and Urban Planning, 136, 28-39. DOI: 10.1016/j.landurbplan.2014.11.011
- Petrasova, A., Petras, V., Van Berkel, D., Harmon, B. A., Mitasova, H., & Meentemeyer, R. K. (2016). [Open Source Approach to Urban Growth Simulation](https://isprs-archives.copernicus.org/articles/XLI-B7/953/2016/isprs-archives-XLI-B7-953-2016.pdf). Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., XLI-B7, 953-959. DOI: 10.5194/isprsarchives-XLI-B7-953-2016

## AUTHOR

Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.futures.potsurface.md -->

## DESCRIPTION

Module *r.futures.potsurface* is a support tool for computing
development probability surface based on maps and coefficients selected
by *[r.futures.potential](r.futures.potential.md)*. It computes the
initial probability surface used in the patch growing algorithm in
*[r.futures.pga](r.futures.pga.md)*. It is not necessary to use this
module, however it is useful to inspect the potential surface to better
understand the input data and how the predictors influence the
probability. The values range from 0 (unlikely to be developed) to 1
(high probability of development).

The inputs are the output file from
*[r.futures.potential](r.futures.potential.md)* and the name of the
**subregions** raster map.

## EXAMPLES

```sh
r.futures.potsurface input=potential.csv subregions=counties output=pot_surface
```

![image-alt](r_futures_potsurface.png)

Figure: We can visualize the potential surface in 3D and drape raster
representing developed (red) and undeveloped (green) cells over it.

## SEE ALSO

[FUTURES](r.futures.md), *[r.futures.pga](r.futures.pga.md)*,
*[r.futures.potential](r.futures.potential.md)*,
*[r.futures.devpressure](r.futures.devpressure.md)*,
*[r.futures.demand](r.futures.demand.md)*,
*[r.futures.calib](r.futures.calib.md)*,
*[r.sample.category](r.sample.category.md)*

## REFERENCES

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B.,
    Cunniffe, N. J., & Shoemaker, D. A. (2013). [FUTURES: Multilevel
    Simulations of Emerging Urban-Rural Landscape Structure Using a
    Stochastic Patch-Growing
    Algorithm](https://doi.org/10.1080/00045608.2012.707591). Annals of
    the Association of American Geographers, 103(4), 785-807. DOI:
    10.1080/00045608.2012.707591
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K.
    (2015). [Simulating urbanization scenarios reveals tradeoffs between
    conservation planning
    strategies](https://doi.org/10.1016/j.landurbplan.2014.11.011).
    Landscape and Urban Planning, 136, 28-39. DOI:
    10.1016/j.landurbplan.2014.11.011
- Petrasova, A., Petras, V., Van Berkel, D., Harmon, B. A., Mitasova,
    H., & Meentemeyer, R. K. (2016). [Open Source Approach to Urban
    Growth
    Simulation](https://isprs-archives.copernicus.org/articles/XLI-B7/953/2016/isprs-archives-XLI-B7-953-2016.pdf).
    Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., XLI-B7,
    953-959. DOI: 10.5194/isprsarchives-XLI-B7-953-2016

## AUTHOR

Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

