<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.incora.postproc*** - Postprocesses classification maps containing a mixed pixels class.

## KEYWORDS

[raster](raster.html), [classification](topic_classification.html), [postprocessing](keywords.html#postprocessing)

## SYNOPSIS

<div id="name">

**r.incora.postproc**  

</div>

**r.incora.postproc --help**  

<div id="synopsis">

**r.incora.postproc** **classification**=*name* **elevation**=*name* **coastline**=*name* **water**=*name* **roads**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**classification**=*name* **\[required\]**  
Name of classification map with 7 classes

Name of input raster map

**elevation**=*name* **\[required\]**  
Name of digital elevation model

Name of input raster map

**coastline**=*name* **\[required\]**  
Name of binary land/sea raster

Name of input raster map

**water**=*name* **\[required\]**  
Name of water/non-water raster

Name of input raster map

**roads**=*name* **\[required\]**  
Name of roads raster

Name of input raster map

**output**=*name* **\[required\]**  
Name of output classification map with 6 classes

Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.incora.postproc* uses post processing to deal with mixed pixels identified in v.incora.training_data. Mixed pixels (class 70) are removed from the map. The gaps are then filled using [r.grow.distance](r.grow.distance).

## <span id="example">EXAMPLE</span>

<div class="code">

    r.incora.postproc classification=classification_map output=classification_map_postproc

</div>

## <span id="see-also">SEE ALSO</span>

*[v.incora.training_data](v.incora.training_data), [r.grow.distance](r.grow.distance)*

## <span id="authors">AUTHORS</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.incora.postproc source code](https://github.com/OSGeo/grass-addons/tree/mundialis/r.incora/r.incora.postproc) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/r.incora/r.incora.postproc))

Latest change: Thursday Sep 10 15:05:50 2026 in commit: 9c72d268ff5fd3060e8a5384ba37d3e3dcc30e8f

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
