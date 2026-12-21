<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.odc*** - Omnidirectional connectivity analysis

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [connectivity analysis](keywords.html#connectivity%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.odc**  

</div>

**r.pi.odc --help**  

<div id="synopsis">

**r.pi.odc** \[-**abdm**\] **input**=*name* **output**=*name* \[**mask**=*string*\] **keyval**=*integer* **ratio**=*string* **stats**=*string*\[,*string*,...\] \[**neighbor_level**=*integer*\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

**-b**  
Allow moving on diagonals

**-d**  
Graphical output

**-m**  
Adjacency matrix output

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

**output**=*name* **\[required\]**  
Name for output raster map

**mask**=*string*  
Name of a raster file with a mask (0,1 values)

**keyval**=*integer* **\[required\]**  
Category value of the patches

**ratio**=*string* **\[required\]**  
Compensation method to perform on the values

Options: *none, odd_area, area_odd, odd_perim, perim_odd*

**stats**=*string\[,*string*,...\]* **\[required\]**  
Statistical method to perform on the values

Options: *average, variance, standard deviation, median*

**neighbor_level**=*integer*  
Level of neighbors to analyse

**title**=*"phrase"*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#keyval-setting:" class="toc">keyval setting:</a>
  - <a href="#ratio-setting:" class="toc">Ratio setting:</a>
  - <a href="#neighbourhood-level:" class="toc">Neighbourhood level:</a>
  - <a href="#output:" class="toc">Output:</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.pi.odc* is part of the patch based fragmentation analysis package r.pi.\* (Patch Index). It computes omnidirectional connectivity analysis between patches.

## <span id="notes">NOTES</span>

Several output raster are generated with the defined *output* file name and a suffix of the information provided. All files named \*.FP.\* are providing information concerning the focus patch. All files named \*.TP.\* are providing informaton about the target patches.  
...

The user must specify the names of the raster map layers to be used for *input* and *output*, the *keyval* the *ratio* (area/odd or odd/area) and *stats* used (i.e., average).

Within *r.pi.odc* the following setting have to be set:

### <span id="keyval-setting:">keyval setting:</span>

The *keyval* operator determines which category value is taken for the Patch Index analysis.

### <span id="ratio-setting:">Ratio setting:</span>

The *ratio* operators determine what measure is applied.

### <span id="neighbourhood-level:">Neighbourhood level:</span>

The *neighbor_level* operator determines which neighbourhood level is used. *0* produces output for the focus patch itself, *1* assigns the connectivity information of the first omnidirectional neighbours to the focus patch, hence the connectivity of the surrouding fragments. This value can be increased for analysing the more distant neighbours.

### <span id="output:">Output:</span>

Various output files are autmatically created with the pattern \$output.\* The ... *FP* describes attributes of the fokus patch (area and area of the odd) *TP* describes attributes of the target patch (all neighbouring patches around the FP) - separated by the statsmethod (average, median, variance, stddev) *ratio* describes which ratio is taken for all TPs. The output raster files are named accordingly:  
\*.FP.area: size of the patch  
\*.FP.odd: size of the isolation area  
\*.FP.odd_area: ratio of size of patch and size of isolaton area  
\*.TP.no: amount of neighbouring patches  
\*.TP.area.avg: average size of all neighbouring patches  
\*.TP.odd.avg: average size of all isolation areas of neighbouring patches  
\*.TP.odd_area.avg: average ratio of isolation area to patch size  
\*.diagram: (if flag -d active) isolation areas and border are depicted

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    r.pi.odc input=landclass96 output=odc keyval=5 ratio=odd_area stats=average neighbor_level=0 -d

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.fnn](r.pi.fnn.html), [r.pi.enn](r.pi.enn.html), [r.pi.graph](r.pi.graph.html), [r.pi.index](r.pi.index.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.odc source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.odc) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.odc))

Latest change: Friday Nov 20 16:39:26 2026 in commit: c4ff6550e8171802398bb098e4ef81fda014cc18

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
