# v.what.rast.multi

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.what.rast.multi`
> **Language**: make, python. Entry point: `v.what.rast.multi.py`.
> **Status**: local source; not necessarily published online.

Uploads values of multiple rasters at positions of vector points to the table.

## Interface (from parser directives / C definitions)

Flags:

- `-i` Interpolate values from the nearest four cells
- `-m` When no column names are provided, the column names are created using the names of the input layers. Using this flag will retain the mapset part of the name (if given), but replacing the @ for an underscore.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Or data source for direct OGR access |
| layer | string | no | no | 1 | Vector features can have category values in different layers. |
| type | string | no | yes | point | Input feature type |
| name | string | yes | yes |  | Name of existing raster map to be queried |
| name | string | no | yes |  | Names of attribute columns to be updated with the query result |
| sql_query | string | no | no |  | Example: income < 1000 and population >= 10000 |

## Source map

- `v.what.rast.multi.py`: `strip_mapset@119`, `main@124`

## Documentation found in the project

<!-- source: v.what.rast.multi.html -->

## DESCRIPTION

*v.what.rast.multi* retrieves raster value from a given set of raster map for each point or centroid stored in a given vector map. It can update a **column** in the linked vector attribute table with the retrieved raster cell value or print it. It is essentially a wrapper around *v.what.rast*.

The column type needs to be numeric (integer, float, double, ...). If the column doesn't exist in the vector attribute table than the module will create the new column of type corresponding with the input raster map.

If the **-p** flag is used, then the attribute table is not updated and the results are printed to standard output.

If the **-i** flag is used, then the value to be uploaded to the database is interpolated from the four nearest raster cells values using an inverse distance weighting method (IDW). This is useful for cases when the vector point density is much higher than the raster cell size.

## NOTES

Points and centroid with shared category number cannot be processed. To solved this, unique categories may be added with *[v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html)* in a separate layer.

If multiple points have the same category, the attribute value is set to NULL. If the raster value is NULL, then attribute value is set to NULL.

*v.what.rast.multi* operates on the attribute table. To modify the vector geometry instead, use *[v.drape](https://grass.osgeo.org/grass-stable/manuals/v.drape.html)*.

Categories and values are output unsorted with the print flag. To sort them pipe the output of this module into the UNIX `sort` tool (`sort -n`). If you need coordinates, after sorting use *[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html)* and the UNIX `paste` tool (`paste -d'|'`). In the case of a NULL result, a "`*`" will be printed in lieu of the value.

The interpolation flag is only useful for continuous value raster maps, if a categorical raster is given as input the results will be nonsense. Since the search window is limited to four raster cells there may still be raster cell-edge artifacts visible in the results, this compromise has been made for processing speed. If one or more of the nearest four raster cells is NULL, then only the raster cells containing values will be used in the weighted average.

## EXAMPLES

### Transferring raster values into existing attribute table of vector points map

Reading values from raster map at position of vector points, writing these values into a column of the attribute table connected to the vector map:

<div class="code">

    # set computational region
    g.region raster=slope -p

    # work on copy of original geodetic points map
    g.copy vector=geodetic_pts,mygeodetic_pts

    # query raster cells
    v.what.rast.multi map=mygeodetic_pts raster=elev_state_500m,slope,aspect columns=elevation,slope,aspect

    # print results
    v.db.select map=mygeodetic_pts columns=elevatin,slope,aspect separator=comma where="SLOPE > 0"

</div>

## SEE ALSO

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html)*

## AUTHOR

Pierre Roudier

<!-- source: v.what.rast.multi.md -->

## DESCRIPTION

*v.what.rast.multi* retrieves raster value from a given set of raster
map for each point or centroid stored in a given vector map. It can
update a **column** in the linked vector attribute table with the
retrieved raster cell value or print it. It is essentially a wrapper
around *v.what.rast*.

The column type needs to be numeric (integer, float, double, ...). If
the column doesn't exist in the vector attribute table than the module
will create the new column of type corresponding with the input raster
map.

If the **-p** flag is used, then the attribute table is not updated and
the results are printed to standard output.

If the **-i** flag is used, then the value to be uploaded to the
database is interpolated from the four nearest raster cells values using
an inverse distance weighting method (IDW). This is useful for cases
when the vector point density is much higher than the raster cell size.

## NOTES

Points and centroid with shared category number cannot be processed. To
solved this, unique categories may be added with
*[v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html)*
in a separate layer.

If multiple points have the same category, the attribute value is set to
NULL. If the raster value is NULL, then attribute value is set to NULL.

*v.what.rast.multi* operates on the attribute table. To modify the
vector geometry instead, use
*[v.drape](https://grass.osgeo.org/grass-stable/manuals/v.drape.html)*.

Categories and values are output unsorted with the print flag. To sort
them pipe the output of this module into the UNIX `sort` tool
(`sort -n`). If you need coordinates, after sorting use
*[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html)*
and the UNIX `paste` tool (`paste -d'|'`). In the case of a NULL result,
a "`*`" will be printed in lieu of the value.

The interpolation flag is only useful for continuous value raster maps,
if a categorical raster is given as input the results will be nonsense.
Since the search window is limited to four raster cells there may still
be raster cell-edge artifacts visible in the results, this compromise
has been made for processing speed. If one or more of the nearest four
raster cells is NULL, then only the raster cells containing values will
be used in the weighted average.

## EXAMPLES

### Transferring raster values into existing attribute table of vector points map

Reading values from raster map at position of vector points, writing
these values into a column of the attribute table connected to the
vector map:

```sh
# set computational region
g.region raster=slope -p

# work on copy of original geodetic points map
g.copy vector=geodetic_pts,mygeodetic_pts

# query raster cells
v.what.rast.multi map=mygeodetic_pts raster=elev_state_500m,slope,aspect columns=elevation,slope,aspect

# print results
v.db.select map=mygeodetic_pts columns=elevatin,slope,aspect separator=comma where="SLOPE > 0"

```

## SEE ALSO

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html)*

## AUTHOR

Pierre Roudier

