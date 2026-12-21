<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.graph.dec*** - Graph Theory - successive criteria-based deletion of patches.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [connectivity analysis](keywords.html#connectivity%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.graph.dec**  

</div>

**r.pi.graph.dec --help**  

<div id="synopsis">

**r.pi.graph.dec** \[-**al**\] **input**=*name* \[**id**=*string*\] **output**=*string* **keyval**=*integer* **distance**=*float* **neighborhood**=*string* **index**=*string* **choice**=*string* \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

**-l**  
Set to perform deletion for the whole landscape rather than cluster-wise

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

**id**=*string*  
Base name for the ID raster files

**output**=*string* **\[required\]**  
Name of the output ASCII file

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

**choice**=*string* **\[required\]**  
Cluster index

Options: *smallest_first, biggest_first, random, link_min, link_max*

**seed**=*integer*  
Seed for the random number generation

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

Graph Theory - successive criteria-based deletion of patches.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.graph.dec source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.graph.dec) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.graph.dec))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
