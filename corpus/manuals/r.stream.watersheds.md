<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.stream.watersheds*** - Sub-watershed and sub-stream delineation based on the drainage direction and a gridded stream network.

## KEYWORDS

[raster](raster.html), [stream](topic_stream.html), [drainage](keywords.html#drainage), [hydrology](keywords.html#hydrology)

## SYNOPSIS

<div id="name">

**r.stream.watersheds**  

</div>

**r.stream.watersheds --help**  

<div id="synopsis">

**r.stream.watersheds** **drainage**=*name* **stream**=*name* \[**folder**=*name*\] \[**cpu**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**drainage**=*name* **\[required\]**  
Name of the drainage direction raster (generated with r.watershed)

**stream**=*name* **\[required\]**  
Name of the stream network raster

**folder**=*name*  
Provide the full folder path and name where the sub-watersheds and sub-streams should be stored

Default: *GISDBASE/folder_structure*

**cpu**=*float*  
Number of CPUs used for the parallel computation

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Delineate the upstream contributing area ('sub-watershed') and stream sections ('sub-stream') for each grid cell of a stream network.

## <span id="references">REFERENCES</span>

Sami Domisch, Giuseppe Amatulli, Walter Jetz (2015): *Near-global freshwater-specific environmental variables for biodiversity analyses in 1 km resolution*, Scientific Data 2, 150073, [DOI:10.1038/sdata.2015.73](https://dx.doi.org/10.1038/sdata.2015.73)

## <span id="authors">AUTHORS</span>

Giuseppe Amatulli  
Sami Domisch

## SOURCE CODE

Available at: [r.stream.watersheds source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.stream.watersheds) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.stream.watersheds))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
