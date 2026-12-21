<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel_1.water.worker*** - i.sentinel_1.water.worker is a worker addon for the parallel processing of i.sentinel_1.water.

## KEYWORDS

[temporal](temporal.html), [Sentinel-1](topic_Sentinel-1.html)

## SYNOPSIS

<div id="name">

**i.sentinel_1.water.worker**  

</div>

**i.sentinel_1.water.worker --help**  

<div id="synopsis">

**i.sentinel_1.water.worker** \[-**m**\] **input**=*string* **output**=*string* \[**memory**=*memory in MB*\] **mapsetid**=*name* **hand_rast**=*string* \[**hand_max**=*string*\] **polarisation**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Copy and apply MASK from original mapset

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

**input**=*string* **\[required\]**  
S-1 map name

S-1 data must be calibrated and in logarithmic scale (dB). The second last part of the scene name split by '\_' must contain the polarisation (VV or VH)

**output**=*string* **\[required\]**  
Output binary water map

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**mapsetid**=*name* **\[required\]**  
Name of new mapset to run i.sentinel_1.water

**hand_rast**=*string* **\[required\]**  
Name of the HAND index raster

Raster containing Height Above Nearest Drainage (HAND) values

**hand_max**=*string*  
Maximum HAND value (meters above drainage network) where water areas are assumed

Default: *15.0*

**polarisation**=*string* **\[required\]**  
Polarisation: VV or VH

Options: *VV, VH*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel_1.water.worker* is a worker Addon to run *i.sentinel_1.water* in parallel in a dedicated mapset.

## <span id="notes">NOTES</span>

## <span id="see-also">SEE ALSO</span>

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.html)*

*[i.sentinel_1.water](i.sentinel_1.water.html) (addon)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel_1.water.worker source code](https://github.com/OSGeo/grass-addons/tree/mundialis/t.sentinel_1.water/i.sentinel_1.water.worker) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/t.sentinel_1.water/i.sentinel_1.water.worker))

Latest change: Friday Sep 11 11:03:37 2026 in commit: cace72565b69eadeaa6716f2f2f7d7393e64f669

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
