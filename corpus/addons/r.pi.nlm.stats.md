# r.pi.nlm.stats

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.nlm.stats`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Neutral Landscape Generator - index statistics

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output |  |  |  |  | Name for output ASCII-file (use out=- for stdout) |
| keyval |  |  |  |  |  |
| nullval |  |  |  |  | Values marking areas from the input file,  |
| landcover |  |  |  |  | Landcover in percent |
| sharpness |  |  |  |  | Small values produce smooth structures, great values |
| n |  |  |  |  | Number of maps to generate |
| method |  |  |  |  | Operation to perform on fragments |
| statmethod |  |  |  |  | Statistical method to perform on the values |
| seed |  |  |  |  | Seed for random number generator |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `fractal.c`: `create_map@3`
- `func.c`: `GetCell@3`, `SetCell@18`, `UpSample@52`, `MinMax@85`, `CutValues@105`, `FractalIter@194`
- `main.c`: `main@51`
- `method.c`: `f_area@3`, `f_perim@15`, `f_shapeindex@34`, `f_borderindex@54`, `f_compactness@84`, `f_asymmetry@114`, `f_area_perim_ratio@159`, `f_frac_dim@179`, `dist@199`, `min_dist@211`, `f_nearest_dist@237`

## Documentation found in the project

<!-- source: r.pi.nlm.stats.html -->

## DESCRIPTION

Neutral Landscape Generator - index statistics

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## SEE ALSO

*[r.pi.nlm](r.pi.nlm.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.nlm.stats.md -->

## DESCRIPTION

Neutral Landscape Generator - index statistics

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

```sh
g.region -d
...
```

## SEE ALSO

*[r.pi.nlm](r.pi.nlm.md), [r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

