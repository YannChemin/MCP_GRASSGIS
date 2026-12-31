# r.pi.prob.mw

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.prob.mw`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Probability analysis of 2 random points being in the same patch.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| mask |  |  |  |  | Name of the mask raster file |
| keyval |  |  |  |  | Category value of the patches |
| n |  |  |  |  | Number of tests |
| size |  |  |  |  | Size of the output matrix |
| distance |  |  |  |  | Maximum distance at which two patches are seen as one |

## Source map

- `analysis.c`: `perform_test@24`
- `frag.c`: `writeFragments_dist@121`
- `main.c`: `main@29`

## Documentation found in the project

<!-- source: r.pi.prob.mw.html -->

## DESCRIPTION

Probability analysis of 2 random points being in the same patch.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.prob.mw.md -->

## DESCRIPTION

Probability analysis of 2 random points being in the same patch.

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
[r.pi.graph](r.pi.graph.md), [r.pi.graph.dec](r.pi.graph.dec.md),
[r.pi.graph.pr](r.pi.graph.pr.md), [r.pi.graph.red](r.pi.graph.red.md),
[r.pi.grow](r.pi.grow.md), [r.pi.import](r.pi.import.md),
[r.pi.index](r.pi.index.md), [r.pi.lm](r.pi.lm.md),
[r.pi.odc](r.pi.odc.md), [r.pi.rectangle](r.pi.rectangle.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

