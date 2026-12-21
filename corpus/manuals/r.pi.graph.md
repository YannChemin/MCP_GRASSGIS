<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.graph*** - Graph Theory for connectivity analysis.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [connectivity analysis](keywords.html#connectivity%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.graph**  

</div>

**r.pi.graph --help**  

<div id="synopsis">

**r.pi.graph** \[-**a**\] **input**=*name* **output**=*string* **keyval**=*integer* **distance**=*float* **neighborhood**=*string* **index**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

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
Name of input raster map

**output**=*string* **\[required\]**  
Name of the new raster file

**keyval**=*integer* **\[required\]**  
Key value

**distance**=*float* **\[required\]**  
Bounding distance \[0 for maximum distance\]

**neighborhood**=*string* **\[required\]**  
Neighborhood definition

Options: *nearest_neighbor, relative_neighbor, gabriel, spanning_tree*

**index**=*string* **\[required\]**  
Cluster index

Options: *connectance_index, gyration_radius, cohesion_index, percent_patches, percent_area, number_patches, number_links, mean_patch_size, largest_patch_size, largest_patch_diameter, graph_diameter*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Graph Theory for connectivity analysis.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset using class 5 (forest): Computing a graph of all patches (4 neighbourhood rule) using a maximum distance of 10 pixel, the Gabriel method and as resulting index the *largest patch diameter*:

<div class="code">

    r.pi.graph input=landclass96 output=landclass96_graph keyval=5 distance=10 neighborhood=gabriel index=largest_patch_diameter

</div>

the results are 2 files:  
landclass96_graph: the information of the index are provided (here a range of 3-589 of patch diameter)  
landclass96_graph_clusters: the generated cluster IDs are provided (here 16 clusters are identified), doing it with a distance of 5 pixel is resulting in a total of 66 clusters.

## <span id="see-also">SEE ALSO</span>

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.graph source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.graph) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.graph))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
