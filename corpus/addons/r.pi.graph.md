# r.pi.graph

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.graph`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Graph Theory for connectivity analysis.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output |  |  |  |  | Name of the new raster file |
| keyval |  |  |  |  | Key value |
| distance |  |  |  |  | Bounding distance [0 for maximum distance] |
| neighborhood |  |  |  |  | Neighborhood definition |
| index |  |  |  |  | Cluster index |

## Source map

- `draw.c`: `flood_fill@3`
- `func.c`: `dist@3`, `min_dist@15`, `nearest_points@41`, `get_dist_matrix@92`, `get_nearest_neighbor@111`, `FindCluster@128`, `FindClusters@171`, `f_nearest_neighbor@194`, `f_relative_neighbor@208`, `f_gabriel@249`, `f_spanning_tree@290`, `f_connectance_index@368`, `f_gyration_radius@397`, `f_cohesion_index@432`, `f_percent_patches@469`, `f_percent_area@481`, `f_number_patches@501`, `f_number_links@511`, `f_mean_patch_size@534`, `f_largest_patch_size@553`, `get_diameter@575`, `f_largest_patch_diameter@600`, `f_graph_diameter_max@623`
- `hull.c`: `is_less@3`, `concave@16`, `sort_vertices@28`, `convex_hull_cluster@86`, `convex_hull@219`
- `main.c`: `main@64`

## Documentation found in the project

<!-- source: r.pi.graph.html -->

## DESCRIPTION

Graph Theory for connectivity analysis.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset using class 5 (forest): Computing a graph of all patches (4 neighbourhood rule) using a maximum distance of 10 pixel, the Gabriel method and as resulting index the *largest patch diameter*:

<div class="code">

    r.pi.graph input=landclass96 output=landclass96_graph keyval=5 distance=10 neighborhood=gabriel index=largest_patch_diameter

</div>

the results are 2 files:  
landclass96_graph: the information of the index are provided (here a range of 3-589 of patch diameter)  
landclass96_graph_clusters: the generated cluster IDs are provided (here 16 clusters are identified), doing it with a distance of 5 pixel is resulting in a total of 66 clusters.

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.graph.md -->

## DESCRIPTION

Graph Theory for connectivity analysis.

## NOTES

...

## EXAMPLE

An example for the North Carolina sample dataset using class 5 (forest):
Computing a graph of all patches (4 neighbourhood rule) using a maximum
distance of 10 pixel, the Gabriel method and as resulting index the
*largest patch diameter*:

```sh
r.pi.graph input=landclass96 output=landclass96_graph keyval=5 distance=10 neighborhood=gabriel index=largest_patch_diameter
```

the results are 2 files:  
landclass96\_graph: the information of the index are provided (here a
range of 3-589 of patch diameter)  
landclass96\_graph\_clusters: the generated cluster IDs are provided
(here 16 clusters are identified), doing it with a distance of 5 pixel
is resulting in a total of 66 clusters.

## SEE ALSO

*[r.pi.corearea](r.pi.corearea.md), [r.pi.corr.mw](r.pi.corr.mw.md),
[r.pi.csr.mw](r.pi.csr.mw.md), [r.pi.export](r.pi.export.md),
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

