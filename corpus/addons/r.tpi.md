# r.tpi

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.tpi`
> **Language**: make, python. Entry point: `r.tpi.py`.
> **Status**: local source; not necessarily published online.

Calculates the multiscale topographic position index

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes | no |  | Input DEM from which to calculate mTPI |
| minradius | integer | yes |  | 1 | Minimum neighborhood radius in cells for DEM smoothing |
| maxradius | integer | yes |  | 31 | Maximum neighborhood radius in cells for DEM smoothing |
| steps | integer | yes |  | 5 | Number of steps to use for DEM generalization between minradius and maxradius |
| output |  | yes |  |  | Multi-scale topographic position index |

## Source map

- `r.tpi.py`: `cleanup@67`, `main@72`

## Documentation found in the project

<!-- source: r.tpi.html -->

## DESCRIPTION

*r.tpi*calculates a multiscale version of the Topographic Position Index (TPI) of Guisan et al. (1999). The TPI is calculated by averaging a DEM over a user-specified moving window size and subtracting the original DEM from the averaged version to get the residual. This has the effect of extracting finer-scale landforms from regional-scale relief. Positive TPI values represent ridges or hills, and negative TPI values represent valleys or pits.

Unlike the original TPI, *r.tpi* implements a multiscale version that calculates a standardized TPI over multiple neighborhood radii from *minradius* to *maxradius*, starting at the largest neighborhood size. For subsequent steps, the standardized TPI is updated with pixels where the absolute TPI values exceed the TPI values of the previous step. For large neighborhoods \> 15, resampling is used rather than a focal function to generalize the DEM.

## EXAMPLE

<div class="code">

    g.region raster=elevation@PERMANENT -a
    r.tpi input=elevation@PERMANENT minradius=1 maxradius=25 steps=5 output=tpi

</div>

![Multiscale TPI](r_tpi.png)

## REFERENCES

Guisan, A., S. B. Weiss, A. D. Weiss 1999. GLM versus CCA spatial modeling of plant species distribution. Plant Ecology 143: 107-122

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),*

## AUTHOR

Steven Pawley

<!-- source: r.tpi.md -->

## DESCRIPTION

*r.tpi*calculates a multiscale version of the Topographic Position Index
(TPI) of Guisan et al. (1999). The TPI is calculated by averaging a DEM
over a user-specified moving window size and subtracting the original
DEM from the averaged version to get the residual. This has the effect
of extracting finer-scale landforms from regional-scale relief. Positive
TPI values represent ridges or hills, and negative TPI values represent
valleys or pits.

Unlike the original TPI, *r.tpi* implements a multiscale version that
calculates a standardized TPI over multiple neighborhood radii from
*minradius* to *maxradius*, starting at the largest neighborhood size.
For subsequent steps, the standardized TPI is updated with pixels where
the absolute TPI values exceed the TPI values of the previous step. For
large neighborhoods \> 15, resampling is used rather than a focal
function to generalize the DEM.

## EXAMPLE

```sh
g.region raster=elevation@PERMANENT -a
r.tpi input=elevation@PERMANENT minradius=1 maxradius=25 steps=5 output=tpi
```

![image-alt](r_tpi.png)

## REFERENCES

Guisan, A., S. B. Weiss, A. D. Weiss 1999. GLM versus CCA spatial
modeling of plant species distribution. Plant Ecology 143: 107-122

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),*

## AUTHOR

Steven Pawley

