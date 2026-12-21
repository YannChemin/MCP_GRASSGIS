<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.stream.variables*** - Calculation of contiguous stream-specific variables that account for the upstream environment (based on r.stream.watersheds).

## KEYWORDS

[raster](raster.html), [stream](topic_stream.html), [drainage](keywords.html#drainage), [hydrology](keywords.html#hydrology)

## SYNOPSIS

<div id="name">

**r.stream.variables**  

</div>

**r.stream.variables --help**  

<div id="synopsis">

**r.stream.variables** **variable**=*name* **area**=*string* \[**folder**=*name*\] \[**out_folder**=*name*\] **output**=*method*\[,*method*,...\] \[**scale**=*value*\] \[**cpu**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**variable**=*name* **\[required\]**  
Name of raster to be converted into a stream-specific variable

**area**=*string* **\[required\]**  
Area of aggregation: across the sub-watersheds or only across sub-streams

Options: *watershed, stream*

**folder**=*name*  
Provide the full folder path (same as for r.stream.watersheds)

Default: *GISDBASE/folder_structure*

**out_folder**=*name*  
Provide the full folder path for the output stream-specific variable

Default: *GISDBASE/stream-specific_variables*

**output**=*method\[,*method*,...\]* **\[required\]**  
Provide the output aggregation method for the stream-specific variable

upstream cells numbers, minimum, maximum, range, mean, standard deviation, coefficient of variation, sum. Output datatype is Int32

Options: *cells, min, max, range, mean, stddev, coeff_var, sum*

**scale**=*value*  
Provide a scale factor to multiply or divide the final stream-specific variable

Provide it e.g. if input raster values are between -1 and 1, use scale=1000 to inicrease the number of decimals - all outputs will be rounded to integers

Default: *1*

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

Calculation of contiguous stream-specific variables that account for the upstream environment (based on r.stream.watersheds).

## <span id="references">REFERENCES</span>

Sami Domisch, Giuseppe Amatulli, Walter Jetz (2015): *Near-global freshwater-specific environmental variables for biodiversity analyses in 1 km resolution*, Scientific Data 2, 150073, [DOI:10.1038/sdata.2015.73](https://dx.doi.org/10.1038/sdata.2015.73)

## <span id="authors">AUTHORS</span>

Giuseppe Amatulli  
Sami Domisch

## SOURCE CODE

Available at: [r.stream.variables source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.stream.variables) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.stream.variables))

Latest change: Wednesday Oct 07 22:56:18 2026 in commit: 5d3d145c2632a3b7cf7d1f6ff2b4b320ce6a8deb

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
