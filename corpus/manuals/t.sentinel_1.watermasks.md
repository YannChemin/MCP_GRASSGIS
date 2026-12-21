<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.sentinel_1.watermasks*** - Calculates water masks from Sentinel-1 scenes and registers them in a space time dataset.

## KEYWORDS

[temporal](temporal.html), [Sentinel-1](topic_Sentinel-1.html), [SAR](keywords.html#SAR), [watermasks](keywords.html#watermasks)

## SYNOPSIS

<div id="name">

**t.sentinel_1.watermasks**  

</div>

**t.sentinel_1.watermasks --help**  

<div id="synopsis">

**t.sentinel_1.watermasks** **input**=*string*\[,*string*,...\] **output**=*string* \[**output_title**=*string*\] \[**output_desc**=*string*\] **hand_rast**=*string* \[**hand_max**=*string*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string\[,*string*,...\]* **\[required\]**  
Sentinel-1 scenes

List of Sentinel-1 scenes to process

**output**=*string* **\[required\]**  
Name of output STRDS

**output_title**=*string*  
Title of output STRDS

**output_desc**=*string*  
Description of output STRDS

**hand_rast**=*string* **\[required\]**  
Name of the HAND index raster

Raster containing Height Above Nearest Drainage (HAND) values

**hand_max**=*string*  
Maximum HAND value (meters above drainage network) where water areas are assumed

Default: *15.0*

**memory**=*memory in MB*  
Available memory for running i.segment

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

Number of cores for multiprocessing, -2 is n_cores-1

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.sentinel_1.watermasks* detects water areas in Sentinel-1 GRD scenes using [i.sentinel_1.watermasks](i.sentinel_1.watermasks.html) and registers the watermasks in a space time dataset.

## <span id="notes">NOTES</span>

## <span id="see-also">SEE ALSO</span>

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.html)*

*[i.sentinel_1.import](i.sentinel_1.import.html) (addon), [i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [t.sentinel_1.watermasks source code](https://github.com/OSGeo/grass-addons/tree/mundialis/t.sentinel_1.water/t.sentinel_1.watermasks) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/t.sentinel_1.water/t.sentinel_1.watermasks))

Latest change: Friday Sep 11 11:03:37 2026 in commit: cace72565b69eadeaa6716f2f2f7d7393e64f669

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
