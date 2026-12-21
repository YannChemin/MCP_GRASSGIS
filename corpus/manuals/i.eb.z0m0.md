<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.z0m0*** - Computes momentum roughness length (z0m) and surface roughness for heat transport (z0h) after Bastiaanssen (2004).

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [SEBAL](keywords.html#SEBAL), [SEBS](keywords.html#SEBS), [roughness length](keywords.html#roughness%20length)

## SYNOPSIS

<div id="name">

**i.eb.z0m0**  

</div>

**i.eb.z0m0 --help**  

<div id="synopsis">

**i.eb.z0m0** \[-**h**\] **ndvi**=*name* \[**coef**=*float*\] **hv_max**=*float* **hmr**=*float* **output**=*name* \[**z0h**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
z0h output (You have to input a coef value)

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

**ndvi**=*name* **\[required\]**  
Name of the NDVI map \[-1.0;1.0\]

**coef**=*float*  
Value of the converion factor from z0m and z0h (Bastiaanssen (2005) used 0.1)

Default: *0.1*

**hv_max**=*float* **\[required\]**  
Value of the vegetation height at max(NDVI) i.e. standard C3 crop could be 1.5m

Default: *1.5*

**hmr**=*float* **\[required\]**  
Value of the micro-relief height (h.m-r.) on flat bare ground, most references point to 2cm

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
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.z0m0* calculates the momentum roughness length (z0m) and optionally the surface roughness for heat transport (z0h) as per SEBAL requirements from bastiaanssen (1995). This version is calculating from a NDVI with an deterministic equation, as seen in Bastiaanssen (1995). This is a typical input to sensible heat flux computations of any energy balance modeling.

## <span id="notes">NOTES</span>

The NDVI map input and the ndvi_max operation set, is only to get a linear relationship from NDVI to vegetation height. The latter being related to z0m by a factor 7. If you happen to have a vegetation height (hv) map, then z0m=hv/7 and z0h=0.1\*z0m. There, fixed.

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[i.eb.h0](i.eb.h0.html), [i.eb.h_SEBAL95](i.eb.h_SEBAL95.html), [i.eb.h_iter](i.eb.h_iter.html), [i.eb.z0m](i.eb.z0m.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, The Philippines

## SOURCE CODE

Available at: [i.eb.z0m0 source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.eb.z0m0) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.eb.z0m0))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
