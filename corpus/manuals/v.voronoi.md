<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.voronoi*** - Creates a Voronoi diagram constrained to the extents of the current region from an input vector map containing points or centroids.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [triangulation](keywords.html#triangulation), [skeleton](keywords.html#skeleton)

## SYNOPSIS

<div id="name">

**v.voronoi**  

</div>

**v.voronoi --help**  

<div id="synopsis">

**v.voronoi** \[-**aslt**\] **input**=*name* \[**layer**=*string*\] **output**=*name* \[**smoothness**=*float*\] \[**thin**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Create Voronoi diagram for input areas

**-s**  
Extract skeletons for input areas

**-l**  
Output tessellation as a graph (lines), not areas

**-t**  
Do not create attribute table

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**input**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**output**=*name* **\[required\]**  
Name for output vector map

**smoothness**=*float*  
Factor for output smoothness

Applies to input areas only. Smaller values produce smoother output but can cause numerical instability.

Default: *0.25*

**thin**=*float*  
Maximum dangle length of skeletons

Applies only to skeleton extraction. Default = -1 will extract the center line.

Default: *-1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#voronoi-diagram-for-points" class="toc">Voronoi diagram for points</a>
  - <a href="#voronoi-diagram-for-areas" class="toc">Voronoi diagram for areas</a>
  - <a href="#skeletons-and-center-lines-of-areas" class="toc">Skeletons and center lines of areas</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.voronoi* creates a Voronoi diagram (Thiessen polygons) from points or centroids.

The bounds of the output map are limited by the current region (see *[g.region](g.region.html)*).

The *-a* flag can be used to create a Voronoi diagram for areas.

The *-s* flag can be used to extract the center line of areas or skeletons of areas with *thin* \>= 0. Smaller values for the *thin* option will preserve more detail, while negative values will extract only the center line.

## <span id="notes">NOTES</span>

*v.voronoi* suffers from numerical instability, results can sometimes contain many artefacts. When creating Voronoi diagrams for areas or skeletons for areas, it is highly recommended to simplify the areas first with *[v.generalize](v.generalize.html)*.

Voronoi diagrams may be used for nearest-neighbor flood filling. Give the centroids attributes (start with *[v.db.addcolumn](v.db.addcolumn.html)*), then optionally convert the result to a raster map with *[v.to.rast](v.to.rast.html)*.

The extraction of skeletons and center lines with the *-s* flag is a brute force approach. Faster and more accurate algorithms to extract skeletons from areas exist but are not yet implemented. In the meantime, skeletons and center lines can be simplified with the Douglas-Peucker algorithm: *[v.generalize method=douglas](v.generalize.html)*.

## <span id="example">EXAMPLE</span>

### <span id="voronoi-diagram-for-points">Voronoi diagram for points</span>

This example uses the hospitals in the North Carolina dataset.

<div class="code">

    g.region -p raster=elev_state_500m
    v.voronoi input=hospitals output=hospitals_voronoi

</div>

Result:

<img src="v_voronoi_points.png" data-border="0" />  
*Voronoi diagram for hospitals in North Carolina*

### <span id="voronoi-diagram-for-areas">Voronoi diagram for areas</span>

This example uses urban areas in the North Carolina dataset.

<div class="code">

    g.region -p n=162500 s=80000 w=727000 e=846000 res=500
    v.voronoi input=urbanarea output=urbanarea_voronoi -a

</div>

Result:

<img src="v_voronoi_areas.png" data-border="0" />  
*Voronoi diagram for urban areas in North Carolina*

### <span id="skeletons-and-center-lines-of-areas">Skeletons and center lines of areas</span>

This example uses urban areas in the North Carolina dataset.

<div class="code">

    g.region -p n=161000 s=135500 w=768500 e=805500 res=500
    v.voronoi input=urbanarea output=urbanarea_centerline -s
    v.voronoi input=urbanarea output=urbanarea_skeleton -s thin=2000

</div>

Result:

<img src="v_voronoi_skeleton.png" data-border="0" />  
*Skeleton (blue) and center line (red) for urban areas in North Carolina*

## <span id="references">REFERENCES</span>

*Steve J. Fortune, (1987). A Sweepline Algorithm for Voronoi Diagrams, Algorithmica 2, 153-174 ([DOI](https://doi.org/10.1007/BF01840357)).*

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [v.delaunay](v.delaunay.html), [v.hull](v.hull.html)*

[Voronoi diagram (Wikipedia)](https://en.wikipedia.org/wiki/Voronoi_diagram)

## <span id="authors">AUTHORS</span>

James Darrell McCauley, Purdue University  
GRASS 5 update, improvements: [Andrea Aime](mailto:aaime@libero.it), Modena, Italy  
GRASS 5.7 update: Radim Blazek  
Markus Metz

## SOURCE CODE

Available at: [v.voronoi source code](https://github.com/OSGeo/grass/tree/main/vector/v.voronoi) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.voronoi))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
