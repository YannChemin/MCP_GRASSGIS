<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.export*** - Export of patch based information.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.pi.export**  

</div>

**r.pi.export --help**  

<div id="synopsis">

**r.pi.export** \[-**a**\] **input**=*name* **output**=*string* \[**values**=*string*\] \[**id_raster**=*string*\] \[**patch_raster**=*string*\] **stats**=*string*\[,*string*,...\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name for the output ASCII-file

**values**=*string*  
Name for the output ASCII-file with patch values

**id_raster**=*string*  
Name for the ID raster map

**patch_raster**=*string*  
Name for the patch raster map

**stats**=*string\[,*string*,...\]* **\[required\]**  
Statistical method to perform on the values

Options: *average, variance, standard deviation, median, min, max*

**title**=*"phrase"*  
Title for resultant raster map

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

This module exports raster patch values (no single pixels, but single individual patch values), which can be used for subsequent analysis in R and later import into GRASS again, using [r.pi.import](r.pi.import.html).

## <span id="notes">NOTES</span>

This module...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset: generating a patch index map for later export:

<div class="code">

    r.pi.index input=landclass96 output=landclass96_forestclass5_area keyval=5 method=area

</div>

export this resulting map:

<div class="code">

    r.pi.export input=landclass96_forestclass5_area output=patch_area_out values=patch_area_values id_raster=forestclass5_ID stats=average,variance,min

</div>

various resulting files are generated:  
*patch_area_out*: a text file with the *average*, *variance* and *minimum* statistics as defined above and additionally informaton about the percentage coverage (*landcover*) and the number of fragments (*number*) of the analysed landcover.  
*patch_area_values*: a text file with the actual patch values not the statistics. The first column is providing the corresponding patch ID, which is also existing in the *forestclass5_ID* raster map (here:0-878). The second column is providing the percentage cover of each patch (sum is equal the overall coverage: 0.506). The third column is holding the actual patch index value (here area; e.g. patch 0: 12).

## <span id="see-also">SEE ALSO</span>

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.export source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.export) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.export))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
