<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel.import.worker*** - Imports Sentinel-2 data into a new mapset, and optionally resamples bands to 10m.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**i.sentinel.import.worker**  

</div>

**i.sentinel.import.worker --help**  

<div id="synopsis">

**i.sentinel.import.worker** \[-**ricjn**\] **input**=*name* \[**pattern**=*string*\] \[**pattern_file**=*string*\] **mapsetid**=*string* \[**region**=*name*\] \[**memory**=*memory in MB*\] \[**directory**=*string*\] \[**metadata**=*name*\] \[**cloud_output**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Reproject raster data using r.import if needed

**-i**  
Resample 20/60m bands to 10m using r.resamp.interp

**-c**  
Import cloud masks as raster maps

**-j**  
Write metadata json for each band to LOCATION/MAPSET/json folder

**-n**  
reclassify pixels with value 0 to null() using i.zero2null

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
Name of input directory with downloaded Sentinel data

**pattern**=*string*  
Band name pattern to import

**pattern_file**=*string*  
File name pattern to import

**mapsetid**=*string* **\[required\]**  
ID for mapset

**region**=*name*  
Set current region from named region

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**directory**=*string*  
Directory to hold temporary files (they can be large)

**metadata**=*name*  
Name of directory into which Sentinel metadata json dumps are saved

**cloud_output**=*string*  
Create cloud mask as raster or vector map

Options: *vector, raster*

Default: *vector*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel.import.worker* Imports Sentinel-2 data in a new mapset, and optionally resamples to 10m.

## <span id="see-also">SEE ALSO</span>

*[i.sentinel](i.sentinel.html) module set*

## <span id="author">AUTHOR</span>

Guido Riembauer and Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel.import.worker source code](https://github.com/OSGeo/grass-addons/tree/mundialis/t.sentinel/i.sentinel.import.worker) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/t.sentinel/i.sentinel.import.worker))

Latest change: Friday Sep 11 19:09:53 2026 in commit: 7852d5deeb223b1bd7848d32d0111894079baf2a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
