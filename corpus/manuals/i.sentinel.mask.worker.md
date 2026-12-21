<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel.mask.worker*** - Runs i.sentinel.mask as a worker in different mapsets usually called by t.sentinel.mask.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [cloud detection](keywords.html#cloud%20detection), [shadow](keywords.html#shadow), [reflectance](keywords.html#reflectance)

## SYNOPSIS

<div id="name">

**i.sentinel.mask.worker**  

</div>

**i.sentinel.mask.worker --help**  

<div id="synopsis">

**i.sentinel.mask.worker** \[-**rtsc**\] **newmapset**=*name* \[**input_file**=*name*\] \[**blue**=*name*\] \[**green**=*name*\] \[**red**=*name*\] \[**nir**=*name*\] \[**nir8a**=*name*\] \[**swir11**=*name*\] \[**swir12**=*name*\] \[**cloud_mask**=*name*\] \[**cloud_raster**=*name*\] \[**shadow_mask**=*name*\] \[**shadow_raster**=*name*\] **cloud_threshold**=*integer* **shadow_threshold**=*integer* \[**mtd_file**=*name*\] \[**metadata**=*name*\] \[**scale_fac**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Set computational region to maximum image extent

**-t**  
Do not delete temporary files

**-s**  
Rescale input bands

**-c**  
Compute only the cloud mask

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
Name of new mapset to run i.sentinel.mask

**input_file**=*name*  
Name of the .txt file containing the list of input bands

**blue**=*name*  
Blue input band

**green**=*name*  
Green input band

**red**=*name*  
Red input band

**nir**=*name*  
NIR input band

**nir8a**=*name*  
NIR8a input band

**swir11**=*name*  
SWIR11 input band

**swir12**=*name*  
SWIR12 input band

**cloud_mask**=*name*  
Name of output vector cloud mask

**cloud_raster**=*name*  
Name of output raster cloud mask

**shadow_mask**=*name*  
Name of output vector shadow mask

**shadow_raster**=*name*  
Name of output vector shadow mask

**cloud_threshold**=*integer* **\[required\]**  
Threshold for cleaning small areas from cloud mask (in square meters)

Default: *50000*

**shadow_threshold**=*integer* **\[required\]**  
Threshold for cleaning small areas from shadow mask (in square meters)

Default: *10000*

**mtd_file**=*name*  
Name of the image metadata file (MTD_TL.xml)

**metadata**=*name*  
Name of Sentinel metadata json dump

**scale_fac**=*integer*  
Rescale factor

Default: *10000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel.mask.worker* is a worker module for the parallel execution of **i.sentinel.mask** by **t.sentinel.mask** in different mapsets.

## <span id="see-also">SEE ALSO</span>

*[i.sentinel](i.sentinel.html) module set*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel.mask.worker source code](https://github.com/OSGeo/grass-addons/tree/mundialis/t.sentinel/i.sentinel.mask.worker) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/t.sentinel/i.sentinel.mask.worker))

Latest change: Friday Sep 11 19:09:53 2026 in commit: 7852d5deeb223b1bd7848d32d0111894079baf2a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
