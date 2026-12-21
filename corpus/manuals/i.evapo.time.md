<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.evapo.time*** - Computes temporal integration of satellite ET actual (ETa) following the daily ET reference (ETo) from meteorological station(s).

## KEYWORDS

[imagery](imagery.html), [evapotranspiration](topic_evapotranspiration.html)

## SYNOPSIS

<div id="name">

**i.evapo.time**  

</div>

**i.evapo.time --help**  

<div id="synopsis">

**i.evapo.time** **eta**=*name*\[,*name*,...\] **eta_doy**=*name*\[,*name*,...\] **eto**=*name*\[,*name*,...\] **eto_doy_min**=*float* **start_period**=*float* **end_period**=*float* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**eta**=*name\[,*name*,...\]* **\[required\]**  
Names of satellite ETa raster maps \[mm/d or cm/d\]

**eta_doy**=*name\[,*name*,...\]* **\[required\]**  
Names of satellite ETa Day of Year (DOY) raster maps \[0-400\] \[-\]

**eto**=*name\[,*name*,...\]* **\[required\]**  
Names of meteorological station ETo raster maps \[0-400\] \[mm/d or cm/d\]

**eto_doy_min**=*float* **\[required\]**  
Value of DOY for ETo first day

**start_period**=*float* **\[required\]**  
Value of DOY for the first day of the period studied

**end_period**=*float* **\[required\]**  
Value of DOY for the last day of the period studied

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">References</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.evapo.time* (i.evapo.time_integration) integrates ETa in time following a reference ET (typically) from a set of meteorological stations dataset. Inputs:

- ETa images
- ETa images DOY (Day of Year)
- ETo images
- ETo DOYmin as a single value

Method:

1.  each ETa pixel is divided by the same day ETo and become ETrF
2.  each ETrF pixel is multiplied by the ETo sum for the representative days
3.  Sum all n temporal \[ETrF\*ETo_sum\] pixels to make a summed(ET) in \[DOYmin;DOYmax\]

representative days calculation: let assume i belongs to range \[DOYmin;DOYmax\]

<div class="code">

    DOYbeforeETa[i] = ( DOYofETa[i] - DOYofETa[i-1] ) / 2
    DOYafterETa[i] = ( DOYofETa[i+1] - DOYofETa[i] ) / 2

</div>

## <span id="notes">NOTES</span>

ETo images preparation: If you only have one meteorological station data set, the easiest way is:

<div class="code">

    n=0
    for ETo_val in Eto[1] Eto[2] ...
    do
        r.mapcalc "eto$n = $ETo_val"
        `expr n = n + 1`
    done

</div>

with Eto\[1\], Eto\[2\], etc being a simple copy and paste from your data file of all ETo values separated by an empty space from each other.

If you have several meteorological stations data, then you need to grid them by generating Thiessen polygons or using different interpolation methods for each day.

For multi-year calculations, just continue incrementing DOY values above 366, it will continue working, up to maximum input of 400 satellite images.

![Temporal integration from a weather station](i_evapo_time.png)  
*This is an example of a temporal integration from a weather station as done by Chemin and Alexandridis (2004)*

## <span id="references">References</span>

Chemin and Alexandridis, 2004. Spatial Resolution Improvement of Seasonal Evapotranspiration for Irrigated Rice, Zhanghe Irrigation District, Hubei Province, China. Asian Journal of Geoinformatics, Vol. 5, No. 1, September 2004 ([PDF](https://ikee.lib.auth.gr/record/270217/files/Chemin-Alexandridis.pdf))

## <span id="see-also">SEE ALSO</span>

*[i.eb.eta](i.eb.eta.html), [i.evapo.mh](i.evapo.mh.html), [i.evapo.pt](i.evapo.pt.html), [i.evapo.pm](i.evapo.pm.html), [r.sun](r.sun.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, The Philippines

## SOURCE CODE

Available at: [i.evapo.time source code](https://github.com/OSGeo/grass/tree/main/imagery/i.evapo.time) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.evapo.time))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
