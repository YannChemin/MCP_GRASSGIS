<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.fill.holes*** - Fill holes in areas by keeping only outer boundaries

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [fill](keywords.html#fill), [exterior](keywords.html#exterior), [ring](keywords.html#ring), [perimeter](keywords.html#perimeter)

## SYNOPSIS

<div id="name">

**v.fill.holes**  

</div>

**v.fill.holes --help**  

<div id="synopsis">

**v.fill.holes** **input**=*name* \[**layer**=*string*\] \[**cats**=*range*\] \[**where**=*sql_query*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#topology" class="toc">Topology</a>
  - <a href="#attributes" class="toc">Attributes</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.fill.holes* fills empty spaces inside areas, specifically it preserves areas with centroids while areas without centroids, which typically represent holes, are removed. *v.fill.holes* goes over all areas in a vector map and it preserves only outer boundaries of each area while removing inner boundaries which are considered holes. The holes become part of the area which contained them. No boundaries of these holes are preserved.

<div align="center" style="margin: 10px">

[<img src="v_fill_holes_filled.png" data-border="0" width="600" alt="Several areas, some with holes (left) and the same areas but with holes filled (right)" />](v_fill_holes_filled.png)  
*Figure: Holes inside areas are removed. (a) Original areas with holes and (b) the same areas but with holes filled.*

</div>

In case areas have empty space in between them, i.e., there are holes in the overall coverage, but not in the areas themselves, *v.fill.holes* can't assign this empty space to either of these areas because it does not know which area this empty space should belong to. If the space needs to be filled, this can be resolved by merging the areas around the empty space into one by dissolving their common boundaries. This turns the empty space into a hole inside one single area which turns the situation into a case of one area with a hole.

<div align="center" style="margin: 10px">

[<img src="v_fill_holes_filled_with_dissolve.png" data-border="0" width="600" alt="Two areas with empty space in between (left), both areas merged (middle), and the empty space filled (right)" />](v_fill_holes_filled_with_dissolve.png)  
*Figure: Empty space in between two areas does not belong to either area, so it is filled only after the boundaries between areas are dissolved, i.e., areas merged into one. (a) Original areas with space in between, (b) one area with a hole after dissolving the common boundary, and (c) hole filled.*

</div>

### <span id="topology">Topology</span>

Strictly speaking, in the GRASS topological model, an area is a closed boundary (or a series of connected closed boundaries) which may have a centroid. If it has a centroid, it is rendered as a filled area in displays and this is what is usually considered an area from the user perspective. These are the areas where *v.fill.holes* preserves the associated outer boundary (or boundaries). Other closed boundaries, i.e., those without a centroid, are not carried over to the output. All other features are removed including points and lines.

### <span id="attributes">Attributes</span>

If a specific layer is selected, attributes for that layer are preserved for the areas based on the category or categories associated with each area. By default, layer number 1 is selected. In case there are attribute tables associated with other layers or attributes associated with categories of other features than areas with centroids, this attribute data is not carried over to the output just like the corresponding geometries.

## <span id="example">EXAMPLE</span>

The *lakes* vector map in the North Carolina sample dataset represents islands inside lakes as areas distinguished by attributes. To demonstrate *v.fill.holes*, we will first extract only the lakes which will create holes where the islands were located. Then, we will fill the holes created in the lakes to get the whole perimeter of the lakes including islands. Remove the islands by extracting everything else (results in holes):

<div class="code">

    v.extract input=lakes where="FTYPE != 'ROCK/ISLAND'" output=lakes_only

</div>

Remove the holes:

<div class="code">

    v.fill.holes input=lakes_only output=lakes_filled

</div>

<div align="center" style="margin: 10px">

[<img src="v_fill_holes.png" data-border="0" width="600" alt="Lake without holes overlapping with the lines marking the original" />](v_fill_holes.png)  
*Figure: The filled lake (blue) and borders of the original lakes with islands removed (light blue). Figure shows a smaller area in the north of the data extent.*

</div>

## <span id="see-also">SEE ALSO</span>

- *[v.dissolve](v.dissolve.html)* for removing common boundaries based on attributes,
- *[v.clean](v.clean.html)* for removing topological issues,
- *[r.fillnulls](r.fillnulls.html)* for filling empty spaces in raster maps using interpolation,
- *[r.fill.stats](r.fill.stats.html)* for filling empty spaces in raster maps using statistics.

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU Center for Geospatial Analytics, GeoForAll Lab](http://geospatial.ncsu.edu/)

## SOURCE CODE

Available at: [v.fill.holes source code](https://github.com/OSGeo/grass/tree/main/vector/v.fill.holes) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.fill.holes))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
