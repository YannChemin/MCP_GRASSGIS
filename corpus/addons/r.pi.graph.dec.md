# r.pi.graph.dec

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.graph.dec`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Graph Theory - successive criteria-based deletion of patches.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| id |  |  |  |  | Base name for the ID raster files |
| output |  |  |  |  | Name of the output ASCII file |
| keyval |  |  |  |  | Key value |
| distance |  |  |  |  | Bounding distance [0 for maximum distance] |
| neighborhood |  |  |  |  | Neighborhood definition |
| index |  |  |  |  | Cluster index |
| choice |  |  |  |  | Cluster index |
| seed |  |  |  |  | Seed for the random number generation |

## Source map

- `func.c`: `dist@3`, `min_dist@15`, `nearest_points@45`, `min_dist_to_location@77`, `get_dist_matrix@101`, `get_nearest_neighbor@118`, `find_clusters@175`, `get_diameter@640`
- `main.c`: `main@79`

## Documentation found in the project

<!-- source: r.pi.graph.dec.html -->

## DESCRIPTION

Graph Theory - successive criteria-based deletion of patches.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.graph.dec.md -->

## DESCRIPTION

Graph Theory - successive criteria-based deletion of patches.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

```sh
g.region -d
...
```

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.md), [r.pi.corr.mw](r.pi.corr.mw.md),
[r.pi.csr.mw](r.pi.csr.mw.md), [r.pi.export](r.pi.export.md),
[r.pi.graph](r.pi.graph.md), [r.pi.graph.pr](r.pi.graph.pr.md),
[r.pi.graph.red](r.pi.graph.red.md), [r.pi.grow](r.pi.grow.md),
[r.pi.import](r.pi.import.md), [r.pi.index](r.pi.index.md),
[r.pi.lm](r.pi.lm.md), [r.pi.odc](r.pi.odc.md),
[r.pi.prob.mw](r.pi.prob.mw.md), [r.pi.rectangle](r.pi.rectangle.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

