<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.z0m*** - Computes momentum roughness length (z0m) and surface roughness for heat transport (z0h) after Bastiaanssen (2004).

## KEYWORDS

[imagery](imagery.html), [roughness length](topic_roughness_length.html), [energy balance](keywords.html#energy%20balance), [SEBAL](keywords.html#SEBAL)

## SYNOPSIS

<div id="name">

**i.eb.z0m**  

</div>

**i.eb.z0m --help**  

<div id="synopsis">

**i.eb.z0m** \[-**p**\] **input**=*name* \[**coef**=*float*\] \[**hv_max**=*float*\] \[**hmr**=*float*\] **output**=*name* \[**z0h**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Use SAVI input only with equation of Pawan (2004)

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
Name of the NDVI map \[-1.0;1.0\], SAVI if -p flag

**coef**=*float*  
Value of the conversion factor from z0m and z0h (Bastiaanssen (2005) used 0.1), for -f flag

Default: *0.1*

**hv_max**=*float*  
Value of the vegetation height at max(NDVI) i.e. standard C3 crop could be 1.5m, not needed for -p flag

Default: *1.5*

**hmr**=*float*  
Value of the micro-relief height (h.m-r.) on flat bare ground, most references point to 2cm, not need for -p flag

Default: *0.02*

**output**=*name* **\[required\]**  
Name of the output z0m layer

**z0h**=*name*  
Name of the output z0h layer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.z0m* calculates the momentum roughness length (z0m) and optionally the surface roughness for heat transport (z0h) as per SEBAL requirements from Bastiaanssen (1995). Default: calculating from a NDVI with an deterministic equation, as seen in Bastiaanssen (1995). Flag -p : calculating from a SAVI with an empirical equation, as seen in Pawan (2004). This is a typical input to sensible heat flux computations of any energy balance modeling.

## <span id="notes">NOTES</span>

The NDVI map input and the ndvi_max operation set, is only to get a linear relationship from NDVI to vegetation height. The latter being related to z0m by a factor 7. If you happen to have a vegetation height (hv) map, then z0m=hv/7 and z0h=0.1\*z0m.

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[i.eb.h0](i.eb.h0.html)*

## <span id="references">REFERENCES</span>

- Bastiaanssen, W.G.M., 1995. Regionalization of surface flux densities and moisture indicators in composite terrain; a remote sensing approach under clear skies in mediterranean climates. PhD thesis, Wageningen Agricultural Univ., The Netherland, 271 pp. ([PDF](https://edepot.wur.nl/206553))
- Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/books/evapotranspiration-remote-sensing-and-modeling/a-distributed-benchmarking-framework-for-actual-et-models), [DOI: 10.5772/23571](https://doi.org/10.5772/23571))

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [i.eb.z0m source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.eb.z0m) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.eb.z0m))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
