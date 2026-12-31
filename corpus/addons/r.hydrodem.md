# r.hydrodem

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.hydrodem`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Map indicating real depressions that must not be modified

**Label**: Depression map

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output |  |  |  | 300 | Name of hydrologically conditioned raster map |
| mod |  |  |  | 4 |  |
| size |  |  |  | 4 |  |

## Source map

- `bseg.c`: `bseg_open@7`, `bseg_close@52`, `bseg_put@66`, `bseg_put_row@75`, `bseg_get@84`, `bseg_read_raster@93`, `bseg_write_raster@125`
- `close.c`: `close_map@6`
- `cseg.c`: `cseg_open@7`, `cseg_close@52`, `cseg_put@66`, `cseg_put_row@75`, `cseg_get@84`, `cseg_read_raster@93`, `cseg_write_raster@125`
- `do_astar.c`: `do_astar@19`, `heap_cmp@222`, `sift_up@233`, `heap_add@265`, `heap_drop@294`, `get_slope@345`
- `dseg.c`: `dseg_open@7`, `dseg_close@52`, `dseg_put@66`, `dseg_put_row@75`, `dseg_get@84`, `dseg_read_raster@93`, `dseg_write_raster@125`
- `hydro_con.c`: `is_flat@108`, `fill_sink@146`, `hydro_con@318`, `one_cell_extrema@765`
- `init_search.c`: `init_search@5`
- `load.c`: `ele_round@6`, `load_map@15`
- `main.c`: `main@52`
- `seg.c`: `seg_close@50`, `seg_put@57`, `seg_put_row@66`, `seg_get@75`, `seg_get_row@84`, `seg_flush@93`

## Documentation found in the project

<!-- source: r.hydrodem.html -->

## DESCRIPTION

*r.hydrodem* applies hydrological conditioning (sink removal) to a required input *elevation* map. If the conditioned elevation map is going to be used as input elevation for *r.watershed*, only small sinks should be removed and the amount of modifications restricted with the **mod** option. For other modules such as *r.terraflow* or third-party software, full sink removal is recommended.

## OPTIONS

**input**  
Input map, required: Digital elevation model to be corrected. Gaps in the elevation map that are located within the area of interest should be filled beforehand, e.g. with *r.fillnulls* or *r.resamp.bspline*, to avoid distortions.

**output**  
Output map, required: Hydrologically conditioned digital elevation model. By default, only minor modifications are done and not all sinks are removed.

**size**  
All sinks of up to **size** cells will be removed. Default is 4, if in doubt, decrease and not increase.

**mod**  
All sinks will be removed that require not more than **mod** cells to be modifed. Often, rather large sinks can be removed by carving through only few cells. Default is 4, if in doubt, increase and not decrease.

**-a**  
**Not recommended if input for *r.watershed* is generated.**  
With the **-a** flag set, all sinks will be removed using an impact reduction approach based on Lindsay & Creed (2005). The output will be a depression-less digital elevation model, suitable for e.g. *r.terraflow* or other hydrological analyses that require a depression-less DEM as input.

## NOTES

This module is designed for *r.watershed* with the purpose to slightly denoise a DEM prior to analysis. First, all one-cell peaks and pits are removed, then the actual hydrological corrections are applied. In most cases, the removal of one-cell extrema could already be sufficient to improve *r.watershed* results in difficult terrain, particularly nearly flat areas.

The impact reduction algorithm used by *r.hydrodem* is based on Lindsay & Creed (2005), with some additional checks for hydrological consistency. With complete sink removal, results of *r.terraflow* are very similar to results of *r.watershed*.

*r.hydrodem* uses the same method to determine drainage directions like *r.watershed*.

## REFERENCES

Lindsay, J. B., and Creed, I. F. 2005. Removal of artifact depressions from digital elevation models: towards a minimum impact approach. Hydrological Processes 19, 3113-3126. DOI: [10.1002/hyp.5835](https://doi.org/10.1002/hyp.5835)

## SEE ALSO

*[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.terraflow](https://grass.osgeo.org/grass-stable/manuals/r.terraflow.html), [r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html), [r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html), [r.resamp.bspline](https://grass.osgeo.org/grass-stable/manuals/r.resamp.bspline.html)*

## AUTHOR

Markus Metz

<!-- source: r.hydrodem.md -->

## DESCRIPTION

*r.hydrodem* applies hydrological conditioning (sink removal) to a
required input *elevation* map. If the conditioned elevation map is
going to be used as input elevation for *r.watershed*, only small sinks
should be removed and the amount of modifications restricted with the
**mod** option. For other modules such as *r.terraflow* or third-party
software, full sink removal is recommended.

## OPTIONS

- **input**  
    Input map, required: Digital elevation model to be corrected. Gaps
    in the elevation map that are located within the area of interest
    should be filled beforehand, e.g. with *r.fillnulls* or
    *r.resamp.bspline*, to avoid distortions.
- **output**  
    Output map, required: Hydrologically conditioned digital elevation
    model. By default, only minor modifications are done and not all
    sinks are removed.
- **size**  
    All sinks of up to **size** cells will be removed. Default is 4, if
    in doubt, decrease and not increase.
- **mod**  
    All sinks will be removed that require not more than **mod** cells
    to be modifed. Often, rather large sinks can be removed by carving
    through only few cells. Default is 4, if in doubt, increase and not
    decrease.
- **-a**  
    **Not recommended if input for *r.watershed* is generated.**  
    With the **-a** flag set, all sinks will be removed using an impact
    reduction approach based on Lindsay & Creed (2005). The output will
    be a depression-less digital elevation model, suitable for e.g.
    *r.terraflow* or other hydrological analyses that require a
    depression-less DEM as input.

## NOTES

This module is designed for *r.watershed* with the purpose to slightly
denoise a DEM prior to analysis. First, all one-cell peaks and pits are
removed, then the actual hydrological corrections are applied. In most
cases, the removal of one-cell extrema could already be sufficient to
improve *r.watershed* results in difficult terrain, particularly nearly
flat areas.

The impact reduction algorithm used by *r.hydrodem* is based on Lindsay
& Creed (2005), with some additional checks for hydrological
consistency. With complete sink removal, results of *r.terraflow* are
very similar to results of *r.watershed*.

*r.hydrodem* uses the same method to determine drainage directions like
*r.watershed*.

## REFERENCES

Lindsay, J. B., and Creed, I. F. 2005. Removal of artifact depressions
from digital elevation models: towards a minimum impact approach.
Hydrological Processes 19, 3113-3126. DOI:
[10.1002/hyp.5835](https://doi.org/10.1002/hyp.5835)

## SEE ALSO

*[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html),
[r.terraflow](https://grass.osgeo.org/grass-stable/manuals/r.terraflow.html),
[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html),
[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html),
[r.resamp.bspline](https://grass.osgeo.org/grass-stable/manuals/r.resamp.bspline.html)*

## AUTHOR

Markus Metz

