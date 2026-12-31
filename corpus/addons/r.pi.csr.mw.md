# r.pi.csr.mw

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.csr.mw`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Complete Spatial Randomness analysis on moving window.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| mask |  |  |  |  | Name of the mask raster file |
| keyval |  |  |  |  | Category value of the patches |
| n |  |  |  |  | Number of repetitions to calculate reference value |
| method |  |  |  |  | Method to calculate resulting index |
| size |  |  |  |  | Size of the output matrix |

## Source map

- `analysis.c`: `get_dist_matrix@57`, `get_n_smallest@78`, `perform_test@107`, `clark_evans@128`, `donnelly@194`
- `main.c`: `main@33`

## Documentation found in the project

<!-- source: r.pi.csr.mw.html -->

## DESCRIPTION

Complete Spatial Randomness (CSR) analysis based on a moving window. This function uses either the Clark and Evans (1954) or Donnelly (1978) aggregation index for testing of clustering of point patterns.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset: Compute the CSR for the whole landscape of *landclass96* using class 5 (1000 iteration) using the Clark Evans method:  

<div class="code">

    v.random output=randompoints n=100 zmin=0.0 zmax=0.0
    v.to.rast input=randompoints output=randompoints  use=val val=1
    r.pi.csr.mw input=randompoints keyval=1 n=1000 method=clark_evans output=csr1

</div>

The results for the whole landscape is prompted to the console. Compute the CSR for a defined moving window size of *landclass96* using class 5 (1000 iteration, Clark Evans method):  

<div class="code">

    r.pi.csr.mw input=randompoints keyval=5 n=1000 method=clark_evans size=7 output=csr1

</div>

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.csr.mw.md -->

## DESCRIPTION

Complete Spatial Randomness (CSR) analysis based on a moving window.
This function uses either the Clark and Evans (1954) or Donnelly (1978)
aggregation index for testing of clustering of point patterns.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset: Compute the CSR for
the whole landscape of *landclass96* using class 5 (1000 iteration)
using the Clark Evans method:  

```sh
v.random output=randompoints n=100 zmin=0.0 zmax=0.0
v.to.rast input=randompoints output=randompoints  use=val val=1
r.pi.csr.mw input=randompoints keyval=1 n=1000 method=clark_evans output=csr1
```

The results for the whole landscape is prompted to the console. Compute
the CSR for a defined moving window size of *landclass96* using class 5
(1000 iteration, Clark Evans method):  

```sh
r.pi.csr.mw input=randompoints keyval=5 n=1000 method=clark_evans size=7 output=csr1
```

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.md), [r.pi.corr.mw](r.pi.corr.mw.md),
[r.pi.export](r.pi.export.md), [r.pi.graph](r.pi.graph.md),
[r.pi.graph.dec](r.pi.graph.dec.md), [r.pi.graph.pr](r.pi.graph.pr.md),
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

