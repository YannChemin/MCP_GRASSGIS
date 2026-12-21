<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.import.worker*** - Runs r.import as a worker in different mapsets.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [projection](keywords.html#projection), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.import.worker**  

</div>

**r.import.worker --help**  

<div id="synopsis">

**r.import.worker** \[-**enlo**\] **newmapset**=*name* **input**=*name* \[**band**=*integer*\[,*integer*,...\]\] \[**memory**=*memory in MB*\] \[**output**=*name*\] \[**resample**=*string*\] \[**extent**=*string*\] \[**resolution**=*string*\] \[**resolution_value**=*float*\] \[**title**=*phrase*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Estimate resolution only

**-n**  
Do not perform region cropping optimization

**-l**  
Force Lat/Lon maps to fit into geographic coordinates (90N,S; 180E,W)

**-o**  
Override projection check (use current location's projection)

Assume that the dataset has the same projection as the current location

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

**newmapset**=*name* **\[required\]**  
Name of new mapset to run r.import

**input**=*name* **\[required\]**  
Name of GDAL dataset to be imported

**band**=*integer\[,*integer*,...\]*  
Input band(s) to select (default is all bands)

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**output**=*name*  
Name for output raster map

**resample**=*string*  
Resampling method to use for reprojection

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *nearest*

**nearest**: nearest neighbor

**bilinear**: bilinear interpolation

**bicubic**: bicubic interpolation

**lanczos**: lanczos filter

**bilinear_f**: bilinear interpolation with fallback

**bicubic_f**: bicubic interpolation with fallback

**lanczos_f**: lanczos filter with fallback

**extent**=*string*  
Output raster map extent

Options: *input, region*

Default: *input*

**input**: extent of input map

**region**: extent of current region

**resolution**=*string*  
Resolution of output raster map (default: estimated)

Options: *estimated, value, region*

Default: *estimated*

**estimated**: estimated resolution

**value**: user-specified resolution

**region**: current region resolution

**resolution_value**=*float*  
Resolution of output raster map (use with option resolution=value)

**title**=*phrase*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.import.worker* is a worker module for the parallel execution of **r.import** in different mapsets.

## <span id="see-also">SEE ALSO</span>

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.import.worker source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.import.worker) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.import.worker))

Latest change: Tuesday Sep 15 12:30:35 2026 in commit: be0abbb1eda06cb2f8678365d5327f378a11b3db

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
