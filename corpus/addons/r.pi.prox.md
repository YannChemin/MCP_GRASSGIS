# r.pi.prox

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.prox`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Calculates correlation of two raster maps 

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

- `func.c`: `dist@10`, `min_dist@22`, `get_dist_matrix@48`, `f_proximity@68`, `f_modified_prox@93`, `f_neighborhood@121`
- `main.c`: `main@46`

## Documentation found in the project

<!-- source: r.pi.prox.html -->

## DESCRIPTION

Calculates different proximity indices using defined buffer areas.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## SEE ALSO

*[pi.index](r.pi.index.html), [r.pi.neigh](r.pi.neigh.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.prox.md -->

## DESCRIPTION

Calculates different proximity indices using defined buffer areas.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

```sh
g.region -d
...
```

## SEE ALSO

*[pi.index](r.pi.index.md), [r.pi.neigh](r.pi.neigh.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

