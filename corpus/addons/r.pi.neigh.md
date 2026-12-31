# r.pi.neigh

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.neigh`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Raster file with values of patches to use

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| keyval |  |  |  |  | Key value |
| method |  |  |  |  | Operation to perform on fragments |
| min |  |  |  |  | Minimum range for the operation measured by pixels, default 0 |
| max |  |  |  |  | Maximum Range for the operation measured by  |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `func.c`: `dist@10`, `min_dist@22`, `get_dist_matrix@48`
- `main.c`: `main@34`

## Documentation found in the project

<!-- source: r.pi.neigh.html -->

## DESCRIPTION

Neighbourhood analysis - value of patches within a defined range.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## SEE ALSO

*[r.fragment](r.pi.index.html), [r.fragment.dist](r.pi.prox.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.neigh.md -->

## DESCRIPTION

Neighbourhood analysis - value of patches within a defined range.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

```sh
g.region -d
...
```

## SEE ALSO

*[r.fragment](r.pi.index.md), [r.fragment.dist](r.pi.prox.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

