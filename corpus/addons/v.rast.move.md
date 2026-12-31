# v.rast.move

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.rast.move`
> **Language**: make, python. Entry point: `v.rast.move.py`.
> **Status**: local source; not necessarily published online.

Move vertices by distance specified in a raster

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| nulls | string |  |  | warning | zeros;Null value will be converted to zeros;warning;A null value will cause a warning (one for each raster) and will be converted to zero;error;A null value will cause an error |

## Source map

- `tests/conftest.py`: `line_dataset@54`
- `tests/test_v_rast_move.py`: `test_displacement_result@8`, `test_null_options_accepted@30`, `test_nulls_as_zeros@43`, `test_nulls_fail@61`, `test_non_lines_ignored@75`
- `v.rast.move.py`: `move_vector@62`, `main@162`

## Documentation found in the project

<!-- source: v.rast.move.html -->

## DESCRIPTION

*v.rast.move* takes values from raster maps and adds them to X and Y coordinates of features in a vector map vertex by vertex. Works on lines only, other features are ignored and not included in the result. Null values in rasters are turned into zeros by default and a warning is generated. This behavior can be modified by the **nulls** option to either silence the warning with explicit `nulls="zeros"` or the warning can be turned into an error with `nulls="error"`. The rasters are loaded based on the computational region, so the most advantageous use of resources is to set the computational region to match the vector. To avoid issues with vector coordinates at the border of the computational region, it is best to also grow the region one cell on each side. Vector features outside of the computational region always result in an error being reported (regardless of the **nulls** option), but the rasters can have any extent as along as the computational region is set to match the vector.

## NOTES

Unlike *v.perturb* which moves points randomly, *v.rast.move* works on vertices of lines and uses same value for all vertices at a given cell. Unlike v.transform used with raster values in attribute columns, *v.rast.move* operates on individual vertices in the line, not on the whole line (attributes are associated with features, not their vertices).

## EXAMPLES

### Shift in X direction

This example uses the North Carolina sample dataset. Set the computational region to match the vector map and use 100-meter resolution.

<div class="code">

    g.region vector=roadsmajor res=100

</div>

Generate rasters for a shift in X direction (one raster is a wave, the other is zero):

<div class="code">

    g.region vector=roadsmajor res=100
    r.mapcalc expression="a = 1000 * sin(row())"
    r.mapcalc expression="b = 0"

</div>

Use the rasters to move the vector:

<div class="code">

    v.rast.move input=roadsmajor output=roads_moved x_raster=a y_raster=b

</div>

<div align="center" style="margin: 10px">

[<img src="v_rast_move.png" data-border="0" width="600" height="600" alt="Two roads networks" />](v_rast_move.png)  
*Figure: Original (blue) and shifted (red) road network and the X shift values in diverging blue-white-red colors (red shift right, blue shift left, white no shift)*

</div>

## SEE ALSO

- *[v.transform](v.transform.html)* for changing coordinates for the whole vector map or feature by feature based on the attributes,
- *[v.perturb](v.perturb.html)* for randomly changing point positions by small amounts,
- *[r.mapcalc](r.mapcalc.html)* for generating or adjusting the raster maps,
- *[g.region](g.region.html)* to set the computational region before the computation.

## AUTHOR

Vaclav Petras, [NCSU Center for Geospatial Analytics, GeoForAll Lab](https://cnr.ncsu.edu/geospatial)

<!-- source: v.rast.move.md -->

## DESCRIPTION

*v.rast.move* takes values from raster maps and adds them to X and Y
coordinates of features in a vector map vertex by vertex. Works on lines
only, other features are ignored and not included in the result. Null
values in rasters are turned into zeros by default and a warning is
generated. This behavior can be modified by the **nulls** option to
either silence the warning with explicit `nulls="zeros"` or the warning
can be turned into an error with `nulls="error"`. The rasters are loaded
based on the computational region, so the most advantageous use of
resources is to set the computational region to match the vector. To
avoid issues with vector coordinates at the border of the computational
region, it is best to also grow the region one cell on each side. Vector
features outside of the computational region always result in an error
being reported (regardless of the **nulls** option), but the rasters can
have any extent as along as the computational region is set to match the
vector.

## NOTES

Unlike *v.perturb* which moves points randomly, *v.rast.move* works on
vertices of lines and uses same value for all vertices at a given cell.
Unlike v.transform used with raster values in attribute columns,
*v.rast.move* operates on individual vertices in the line, not on the
whole line (attributes are associated with features, not their
vertices).

## EXAMPLES

### Shift in X direction

This example uses the North Carolina sample dataset. Set the
computational region to match the vector map and use 100-meter
resolution.

```sh
g.region vector=roadsmajor res=100
```

Generate rasters for a shift in X direction (one raster is a wave, the
other is zero):

```sh
g.region vector=roadsmajor res=100
r.mapcalc expression="a = 1000 * sin(row())"
r.mapcalc expression="b = 0"
```

Use the rasters to move the vector:

```sh
v.rast.move input=roadsmajor output=roads_moved x_raster=a y_raster=b
```

[![image-alt](v_rast_move.png)](v_rast_move.png)  
*Figure: Original (blue) and shifted (red) road network and the X shift
values in diverging blue-white-red colors (red shift right, blue shift
left, white no shift)*

## SEE ALSO

- *[v.transform](v.transform.md)* for changing coordinates for the
    whole vector map or feature by feature based on the attributes,
- *[v.perturb](v.perturb.md)* for randomly changing point positions by
    small amounts,
- *[r.mapcalc](r.mapcalc.md)* for generating or adjusting the raster
    maps,
- *[g.region](g.region.md)* to set the computational region before the
    computation.

## AUTHOR

Vaclav Petras, [NCSU Center for Geospatial Analytics, GeoForAll
Lab](https://cnr.ncsu.edu/geospatial)

