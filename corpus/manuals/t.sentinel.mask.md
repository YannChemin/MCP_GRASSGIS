<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.sentinel.mask*** - Creates a space time raster data set of cloud masks and shadow masks by running i.sentinel.mask parallelized.

## KEYWORDS

[temporal](temporal.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [cloud detection](keywords.html#cloud%20detection), [shadow detection](keywords.html#shadow%20detection)

## SYNOPSIS

<div id="name">

**t.sentinel.mask**  

</div>

**t.sentinel.mask --help**  

<div id="synopsis">

**t.sentinel.mask** **input**=*string* \[**threshold**=*float*\] **output_clouds**=*string* \[**min_size_clouds**=*float*\] \[**output_shadows**=*string*\] \[**min_size_shadows**=*float*\] \[**metadata**=*name*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string* **\[required\]**  
STRDS with Sentinel-2 scenes (with bands B02,B03,B04,B08,B8A,B11,B12)

**threshold**=*float*  
Minimum ESA cloud percentage to trigger cloud and shadow detection.

Default: *0*

**output_clouds**=*string* **\[required\]**  
STRDS with cloud masks of Sentinel-2 scenes

**min_size_clouds**=*float*  
Value option that sets the minimal area size limit (in hectares) of the clouds

**output_shadows**=*string*  
STRDS with shodow masks of Sentinel-2 scenes

**min_size_shadows**=*float*  
Value option that sets the minimal area size limit (in hectares) of the cloud shadows

**metadata**=*name*  
Name of folder with Sentinel metadata json files

Default is LOCATION/MAPSET/cell_misc/

Default: *default*

**nprocs**=*integer*  
Number of parallel processes to use

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.sentinel.mask* is a GRASS GIS addon Python script to create a space time raster data set of cloud masks and shadow masks by running *i.sentinel.mask* parallelized.

## <span id="example">EXAMPLE</span>

<div class="code">

    t.sentinel.clouds input=s2 output=s2clouds nprocs=12

</div>

## <span id="see-also">SEE ALSO</span>

*[i.sentinel.mask](i.sentinel.mask.html), [t.create](t.create.html), [t.register](t.register.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [t.sentinel.mask source code](https://github.com/OSGeo/grass-addons/tree/mundialis/t.sentinel/t.sentinel.mask) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/t.sentinel/t.sentinel.mask))

Latest change: Friday Sep 11 19:09:53 2026 in commit: 7852d5deeb223b1bd7848d32d0111894079baf2a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
