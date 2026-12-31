# r.pi.corr.mw

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.corr.mw`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Moving window correlation analysis.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| size |  |  |  |  | Neighborhood size |
| max |  |  |  |  | In order to receive more information of the  |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `bufs.c`: `allocate_bufs@13`, `rotate_bufs@32`
- `divr_cats.c`: `divr_cats@5`
- `gather.c`: `gather@11`
- `intr_cats.c`: `intr_cats@5`
- `main.c`: `main@32`
- `null_cats.c`: `null_cats@5`
- `readcell.c`: `readcell@7`

## Documentation found in the project

<!-- source: r.pi.corr.mw.html -->

## DESCRIPTION

*r.pi.corr.mw* provides information concerning the correlation of pixels inside a moving window between two raster files.

It calculates correlation of two raster maps by calculating correlation function of two corresponding rectangular areas for each raster point and writing the result into a new raster map.

## NOTES

This module computes the correlation between two raster files but unlike *r.pi.lm* for moving windows of a specific size. This module is partly based on *r.neighbors* and *r.covar*.

## EXAMPLE

An example for the North Carolina sample dataset: Correlation of all pixels within a 7x7 sized window of two rasters (elevation and slope). The output is multiplied by 10000 for higher precision

<div class="code">

    g.region rast=elevation -p
    r.pi.corr.mw input1=slope input2=elevation output=corrwin1 size=7 max=10000
    r.colors corrwin1 col=bgyr

</div>

## SEE ALSO

*[r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.corr.mw.md -->

## DESCRIPTION

*r.pi.corr.mw* provides information concerning the correlation of pixels
inside a moving window between two raster files.

It calculates correlation of two raster maps by calculating correlation
function of two corresponding rectangular areas for each raster point
and writing the result into a new raster map.

## NOTES

This module computes the correlation between two raster files but unlike
*r.pi.lm* for moving windows of a specific size. This module is partly
based on *r.neighbors* and *r.covar*.

## EXAMPLE

An example for the North Carolina sample dataset: Correlation of all
pixels within a 7x7 sized window of two rasters (elevation and slope).
The output is multiplied by 10000 for higher precision

```sh
g.region rast=elevation -p
r.pi.corr.mw input1=slope input2=elevation output=corrwin1 size=7 max=10000
r.colors corrwin1 col=bgyr
```

## SEE ALSO

*[r.pi.index](r.pi.index.md), [r.pi.lm](r.pi.lm.md), [r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

