<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.evapo.pt*** - Computes evapotranspiration calculation Priestley and Taylor formulation, 1972.

## KEYWORDS

[imagery](imagery.html), [evapotranspiration](topic_evapotranspiration.html)

## SYNOPSIS

<div id="name">

**i.evapo.pt**  

</div>

**i.evapo.pt --help**  

<div id="synopsis">

**i.evapo.pt** \[-**z**\] **net_radiation**=*name* **soil_heatflux**=*name* **air_temperature**=*name* **atmospheric_pressure**=*name* **priestley_taylor_coeff**=*float* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Set negative ETa to zero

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

**net_radiation**=*name* **\[required\]**  
Name of input net radiation raster map \[W/m2\]

**soil_heatflux**=*name* **\[required\]**  
Name of input soil heat flux raster map \[W/m2\]

**air_temperature**=*name* **\[required\]**  
Name of input air temperature raster map \[K\]

**atmospheric_pressure**=*name* **\[required\]**  
Name of input atmospheric pressure raster map \[millibars\]

**priestley_taylor_coeff**=*float* **\[required\]**  
Priestley-Taylor coefficient

Default: *1.26*

**output**=*name* **\[required\]**  
Name of output evapotranspiration raster map \[mm/d\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.evapo.pt* Calculates the diurnal evapotranspiration after Prestley and Taylor (1972). The Priestley-Taylor model (Priestley and Taylor, 1972) is a modification of Penman's more theoretical equation.

## <span id="notes">NOTES</span>

RNETD optional output from *i.evapo.potrad* is giving good results as input for net radiation in this module.

Alpha values:

- 1.32 for estimates from vegetated areas as a result of the increase in surface roughness (Morton, 1983; Brutsaert and Stricker, 1979)
- 1.26 is applicable in humid climates (De Bruin and Keijman, 1979; Stewart and Rouse, 1976; Shuttleworth and Calder, 1979), and temperate hardwood swamps (Munro, 1979)
- 1.74 has been recommended for estimating potential evapotranspiration in more arid regions (ASCE, 1990). This worked well in Greece with University of Thessaloniki.

Alpha values extracted from: [Watflood manual](http://www.civil.uwaterloo.ca/Watflood/Manual/02_03_1.htm).

## <span id="see-also">SEE ALSO</span>

*[i.evapo.mh](i.evapo.mh.html), [i.evapo.pm](i.evapo.pm.html), [i.evapo.time](i.evapo.time.html), [i.eb.netrad](i.eb.netrad.html), [r.sun](r.sun.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, GRASS Development Team, 2007-08

## SOURCE CODE

Available at: [i.evapo.pt source code](https://github.com/OSGeo/grass/tree/main/imagery/i.evapo.pt) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.evapo.pt))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
