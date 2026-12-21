<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.evapo.mh*** - Computes evapotranspiration calculation modified or original Hargreaves formulation, 2001.

## KEYWORDS

[imagery](imagery.html), [evapotranspiration](topic_evapotranspiration.html)

## SYNOPSIS

<div id="name">

**i.evapo.mh**  

</div>

**i.evapo.mh --help**  

<div id="synopsis">

**i.evapo.mh** \[-**zhs**\] **netradiation_diurnal**=*name* **average_temperature**=*name* **minimum_temperature**=*name* **maximum_temperature**=*name* \[**precipitation**=*name*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Set negative ETa to zero

**-h**  
Use original Hargreaves (1985)

**-s**  
Use Hargreaves-Samani (1985)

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

**netradiation_diurnal**=*name* **\[required\]**  
Name of input diurnal net radiation raster map \[W/m2/d\]

**average_temperature**=*name* **\[required\]**  
Name of input average air temperature raster map \[C\]

**minimum_temperature**=*name* **\[required\]**  
Name of input minimum air temperature raster map \[C\]

**maximum_temperature**=*name* **\[required\]**  
Name of input maximum air temperature raster map \[C\]

**precipitation**=*name*  
Name of precipitation raster map \[mm/month\]

Disabled for original Hargreaves (1985)

**output**=*name* **\[required\]**  
Name for output raster map \[mm/d\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.evapo.mh* calculates the reference evapotranspiration (ET) after Hargreaves et al. (1985), Hargreaves and Samani (1985) and the Modified Hargreaves version found in Droogers and Allen (2002).

## <span id="references">REFERENCES</span>

- Hargreaves GL, Hargreaves GH, Riley JP, 1985. Agricultural benefits for Senegal River Basin. Journal of Irrigation and Drainange Engineering, ASCE, 111(2):113-124.
- Droogers P, Allen RG, 2002. Towards a simplified global reference evapotranspiration equation. Irrigation Science.
- Droogers, P., Allen RG. 2002. Estimating reference evapotranspiration under inaccurate data conditions. Irrigation and Drainage Systems 16: 33-45.
- Hargreaves GH, Samani ZA, 1985. Reference crop evapotranspiration from ambient air temperature. American Society of Agricultural Engineers (Microfiche collection)(USA). no. fiche no. 85-2517.

## <span id="see-also">SEE ALSO</span>

*[i.evapo.pt](i.evapo.pt.html), [i.evapo.pm](i.evapo.pm.html), [i.evapo.time](i.evapo.time.html), [r.sun](r.sun.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, GRASS Development team, 2007-2016

## SOURCE CODE

Available at: [i.evapo.mh source code](https://github.com/OSGeo/grass/tree/main/imagery/i.evapo.mh) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.evapo.mh))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
