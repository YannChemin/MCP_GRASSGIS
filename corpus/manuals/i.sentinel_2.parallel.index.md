<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel_2.parallel.index*** - Calculates different indices and texture measures in parallel.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [Index](keywords.html#Index), [parallel](keywords.html#parallel), [NDVI](keywords.html#NDVI), [NDWI](keywords.html#NDWI)

## SYNOPSIS

<div id="name">

**i.sentinel_2.parallel.index**  

</div>

**i.sentinel_2.parallel.index --help**  

<div id="synopsis">

**i.sentinel_2.parallel.index** \[**red**=*name*\] \[**nir**=*name*\] \[**green**=*name*\] \[**blue**=*name*\] \[**swir**=*name*\] **output**=*name* **index**=*string* \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**red**=*name*  
Name of red band

Name of input file

**nir**=*name*  
Name of NIR band

Name of input file

**green**=*name*  
Name of green band

Name of input file

**blue**=*name*  
Name of blue band

Name of input file

**swir**=*name*  
Name of swir band

Name of input file

**output**=*name* **\[required\]**  
Name for output index name

**index**=*string* **\[required\]**  
Index to be calculated

Options: *NDVI, NDWI, NDBI, BSI, asm*

**nprocs**=*integer*  
Number of threads for parallel computing

Number of cores for multiprocessing, -2 is n_cores-1

Default: *-2*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel_2.parallel.index* calculates different indices in parallel.

## <span id="see-also">SEE ALSO</span>

*[i.sentinel](i.sentinel.html) module set [i.sentinel_2](https://github.com/mundialis/i.sentinel_2/blob/main/i.sentinel_2.html) module set for Sentinel-2*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel_2.parallel.index source code](https://github.com/OSGeo/grass-addons/tree/mundialis/i.sentinel_2/i.sentinel_2.parallel.index) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/i.sentinel_2/i.sentinel_2.parallel.index))

Latest change: Tuesday Sep 15 15:26:32 2026 in commit: 041ac26bbc0d5c9d8a15a726da81c512f05545ae

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
