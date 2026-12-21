<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel_1.change*** - Extracts changes from Sentinel-1 Scenes from two dates.

## KEYWORDS

[imagery](imagery.html), [Sentinel](topic_Sentinel.html), [satellite](keywords.html#satellite), [change](keywords.html#change)

## SYNOPSIS

<div id="name">

**i.sentinel_1.change**  

</div>

**i.sentinel_1.change --help**  

<div id="synopsis">

**i.sentinel_1.change** **date1_vv**=*name* **date1_vh**=*name* **date2_vv**=*name* **date2_vh**=*name* \[**change_threshold**=*float*\] \[**min_size**=*float*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**date1_vv**=*name* **\[required\]**  
Input raster map of first date in VV polarization (dB)

Name of input raster map

**date1_vh**=*name* **\[required\]**  
Input raster map of first date in VH polarization (dB)

Name of input raster map

**date2_vv**=*name* **\[required\]**  
Input raster map of second date in VV polarization (dB)

Name of input raster map

**date2_vh**=*name* **\[required\]**  
Input raster map of second date in VH polarization (dB)

Name of input raster map

**change_threshold**=*float*  
Minimum change in ratio (date2/date1) map to be considered (all areas with values from (1-\<change_threshold\>) to (1+\<change_threshold\>) will be considered unchanged)

Options: *0.0-1.0*

Default: *0.75*

**min_size**=*float*  
Minimum size of identified changed areas in ha

Default: *1.0*

**output**=*name* **\[required\]**  
Output raster map containing areas of change

Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel_1.change* is a GRASS GIS addon that extracts areas of changed backscatter values from two Sentinel-1 input scenes. The input backscatter values are expected in dB scale. The addon calculates two polarisation ratios (date2_vv/date1_vv and date2_vh/date1_vh), smoothes them with a median filter in [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html) and applies the user-defined thresholds 1+**change_threshold** and 1-**change_threshold** to identify areas of change. For example, a **change_threshold** of 0.5 would mean that areas with a ratio \<= 0.5 are identified as signal decrease, and areas with a ratio of \>= 1.5 are identified as signal increase.

## <span id="example">EXAMPLE</span>

<div class="code">

    i.sentinel_1.change date1_vv=Date1_Sigma0_VV_log date1_vh=Date1_Sigma0_VH_log date2_vv=Date2_Sigma0_VV_log date2_vh=Date2_Sigma0_VH_log output=changed_areas change_threshold=0.75 min_size=1.0 --o

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html), [r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel_1.change source code](https://github.com/OSGeo/grass-addons/tree/mundialis/i.sentinel_1/i.sentinel_1.change) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/i.sentinel_1/i.sentinel_1.change))

Latest change: Friday Sep 11 09:50:16 2026 in commit: 6b846e1cc72642be1c7e23047da1e9291b69913a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
