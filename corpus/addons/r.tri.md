# r.tri

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.tri`
> **Language**: make, python. Entry point: `r.tri.py`.
> **Status**: local source; not necessarily published online.

Computes the Terrain Ruggedness Index.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Use circular neighborhood

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input elevation raster |
| output |  | yes |  |  | Output Terrain Ruggedness Index (TRI) |
| size | integer | yes |  | 3 | Size of neighbourhood in cells (> 2 and <= 51) |
| exponent | double | no |  | 0.0 | Distance weighting exponent (>= 0 and <= 4.0) |
| processes | integer | no |  | 1 | Number of processing cores for tiled calculation (negative numbers are all cpus -1, -2 etc.) |

## Source map

- `r.tri.py`: `focal_expr@77`, `distance_from_centre@124`, `idw_weights@149`, `tile_shape@197`, `main@220`

## Documentation found in the project

<!-- source: r.tri.html -->

## DESCRIPTION

*r.tri* calculates the Terrain Ruggedness Index (TRI) of Riley et al. (1999). The index represents the mean change in elevation between a grid cell and its neighbours, over a user-specified moving window size. The original calculation in Riley et al. (1999) used only a 3x3 neighbourhood and represented the sum of the absolute deviations between the center pixel and its immediate 8 neighbours. In r.tri, this calculation is modified so that the calculation can be extended over any scale by taking the mean of the absolute deviations.

## NOTES

*r.tri* produces fairly similar results to the average deviation of elevation values, apart from the center pixel is used in place of the mean. In practice, this produces a slightly less smoothed result that can potentially highlight finer-scale terrain features. However, because the terrain ruggedness index does not consider the distance of each cell from the centre cell in it's calculation, the TRI results can become noisy with large window sizes. To avoid this, weighting each cell by the inverse of its distance can be used by setting the *exponent* parameter to \> 0.

Similar to many other GRASS GIS algorithms, cell padding is not performed automatically which will leave null values at the boundaries of the output raster relative to the size of the input raster. To minimize this effect the DEM needs to be buffered/grown prior to using r.tri.

Currently, *r.tri* is implemented using a *r.mapcalc* focal function. This becomes slow for large window sizes. To reduce computational times for large raster datasets, setting *processes* parameter to \> 1 will use a parallelized and tiled calculations that is spread across multiple processing cores. This option requires the GRASS addon [r.mapcalc.tiled](r.mapcalc.tiled.html) to be installed.

## EXAMPLE

<div class="code">

    d.rast map=elev_lid792_1m@PERMANENT
    g.region raster=elev_lid792_1m@PERMANENT -a
    r.tri input=elev_lid792_1m@PERMANENT size=9 output=tri

</div>

![Terrain Ruggedness Index](r_tri.png)

## REFERENCES

Riley, S. J., S. D. DeGloria and R. Elliot (1999). A terrain ruggedness index that quantifies topographic heterogeneity, Intermountain Journal of Sciences, vol. 5, No. 1-4, 1999.

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.mapcalc.tiled](r.mapcalc.tiled.html)*

## AUTHOR

Steven Pawley

<!-- source: r.tri.md -->

## DESCRIPTION

*r.tri* calculates the Terrain Ruggedness Index (TRI) of Riley et al.
(1999). The index represents the mean change in elevation between a grid
cell and its neighbours, over a user-specified moving window size. The
original calculation in Riley et al. (1999) used only a 3x3
neighbourhood and represented the sum of the absolute deviations between
the center pixel and its immediate 8 neighbours. In r.tri, this
calculation is modified so that the calculation can be extended over any
scale by taking the mean of the absolute deviations.

## NOTES

*r.tri* produces fairly similar results to the average deviation of
elevation values, apart from the center pixel is used in place of the
mean. In practice, this produces a slightly less smoothed result that
can potentially highlight finer-scale terrain features. However, because
the terrain ruggedness index does not consider the distance of each cell
from the centre cell in it's calculation, the TRI results can become
noisy with large window sizes. To avoid this, weighting each cell by the
inverse of its distance can be used by setting the *exponent* parameter
to \> 0.

Similar to many other GRASS GIS algorithms, cell padding is not
performed automatically which will leave null values at the boundaries
of the output raster relative to the size of the input raster. To
minimize this effect the DEM needs to be buffered/grown prior to using
r.tri.

Currently, *r.tri* is implemented using a *r.mapcalc* focal function.
This becomes slow for large window sizes. To reduce computational times
for large raster datasets, setting *processes* parameter to \> 1 will
use a parallelized and tiled calculations that is spread across multiple
processing cores. This option requires the GRASS addon
[r.mapcalc.tiled](r.mapcalc.tiled.md) to be installed.

## EXAMPLE

```sh
d.rast map=elev_lid792_1m@PERMANENT
g.region raster=elev_lid792_1m@PERMANENT -a
r.tri input=elev_lid792_1m@PERMANENT size=9 output=tri
```

![image-alt](r_tri.png)

## REFERENCES

Riley, S. J., S. D. DeGloria and R. Elliot (1999). A terrain ruggedness
index that quantifies topographic heterogeneity, Intermountain Journal
of Sciences, vol. 5, No. 1-4, 1999.

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.mapcalc.tiled](r.mapcalc.tiled.md)*

## AUTHOR

Steven Pawley

