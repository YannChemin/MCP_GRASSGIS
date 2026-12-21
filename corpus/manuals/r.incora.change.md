<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.incora.change*** - Runs r.change.stats and does post processing for incora.

## KEYWORDS

[raster](raster.html), [classification](topic_classification.html), [change detection](keywords.html#change%20detection)

## SYNOPSIS

<div id="name">

**r.incora.change**  

</div>

**r.incora.change --help**  

<div id="synopsis">

**r.incora.change** \[-**f**\] **input**=*name* \[**output_cd**=*name*\] \[**output_water**=*name*\] \[**output_bu**=*name*\] \[**output_forest**=*name*\] \[**output_lowveg**=*name*\] \[**output_bare**=*name*\] \[**output_agr**=*name*\] \[**minsize**=*string*\] \[**mode_winsize**=*integer*\] \[**gain_winsize**=*integer*\] \[**gain_thresh**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Filter change detection product using a mode filter of size window_size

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

**input**=*name* **\[required\]**  
Two input raster maps to calculate the change detection on

It is assumed that the second raster is the later one

**output_cd**=*name*  
Name of total output change detection map

Name for output raster map

**output_water**=*name*  
Name of output change detection map of water areas

Name for output raster map

**output_bu**=*name*  
Name of output change detection map of built-up areas

Name for output raster map

**output_forest**=*name*  
Name of output change detection map of forest areas

Name for output raster map

**output_lowveg**=*name*  
Name of output change detection map of low vegetation areas

Name for output raster map

**output_bare**=*name*  
Name of output change detection map of bare soil areas

Name for output raster map

**output_agr**=*name*  
Name of output change detection map of agriculture areas

Name for output raster map

**minsize**=*string*  
Minimum size of changed areas (in ha)

Smaller areas will be deleted from the output raster(s)

Default: *1.0*

**mode_winsize**=*integer*  
Size of mode filter if -f flag is set

-f flag must be set

Default: *3*

**gain_winsize**=*integer*  
Window size of information gain filter in r.change.info

Default: *4*

**gain_thresh**=*string*  
Threshold for the information gain map

All areas \< gain_thresh are omitted from the output maps

Default: *0.5*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.incora.change* runs a change detection based on two input maps and does post processing for incora. The nomenclature is optimized for the incora project. The **-f** flag can be used to to eliminate isolated pixels and edge effects from the change detection product using a mode filter of size window_size.

## <span id="example">EXAMPLE</span>

<div class="code">

    r.incora.change -f input=incora_germany_2019,incora_germany_2020 output_cd=cd_19_20_total output_water=cd_19_20_water output_bu=cd_19_20_built_up output_forest=cd_19_20_forest output_lowveg=cd_19_20_lowvegetation output_bare=cd_19_20_bare_soil output_agr=cd_19_20_agriculture
    # Computes a change map between both classifications, as well as change maps for each class.
    # The resulting change maps will be labelled according to input raster category values, e.g.
    # 1002  Change from 20 to 10
    # 1003  Change from 30 to 10
    # ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.sample.category](r.change.stats) (addon), [r.buffer](r.change.info) (addon), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.incora.change source code](https://github.com/OSGeo/grass-addons/tree/mundialis/r.incora/r.incora.change) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/r.incora/r.incora.change))

Latest change: Thursday Sep 10 15:05:50 2026 in commit: 9c72d268ff5fd3060e8a5384ba37d3e3dcc30e8f

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
