<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.green.biomassfor.recommended*** - Estimates potential bioenergy according to environmental restriction

## KEYWORDS

[raster](raster.html), [biomass](topic_biomass.html)

## SYNOPSIS

<div id="name">

**r.green.biomassfor.recommended**  

</div>

**r.green.biomassfor.recommended --help**  

<div id="synopsis">

**r.green.biomassfor.recommended** **hfmap**=*name* **cmap**=*name* **output_basename**=*name* **management**=*name* **treatment**=*name* \[**restrictions**=*name*\[,*name*,...\]\] \[**hydro**=*name*\] \[**buffer_hydro**=*integer*\] \[**zone_less**=*name*\] \[**energy_tops_hf**=*float*\] \[**energy_cormometric_vol_hf**=*float*\] \[**energy_tops_cop**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**hfmap**=*name* **\[required\]**  
Bioenergy potential map for High Forest in MWh/m3

**cmap**=*name* **\[required\]**  
Bioenergy potential map for Coppice in MWh/m3

**output_basename**=*name* **\[required\]**  
Basename for final recommended maps of bioenergy (HF,CC and total)

**management**=*name* **\[required\]**  
Map of forest management (1: high forest, 2:coppice)

**treatment**=*name* **\[required\]**  
Map of forest treatment (1: final felling, 2:thinning)

**restrictions**=*name\[,*name*,...\]*  
Area with absolute restrictions (protected areas, urban parks etc.)

**hydro**=*name*  
Rivers network

**buffer_hydro**=*integer*  
Buffer area for rivers

Default: *0*

**zone_less**=*name*  
Civic use

**energy_tops_hf**=*float*  
Energy for tops and branches in high forest in MWh/m3

Default: *0.49*

**energy_cormometric_vol_hf**=*float*  
Energy for tops and branches for high forest in MWh/m3

Default: *1.97*

**energy_tops_cop**=*float*  
Energy for tops and branches for Coppices in MWh/m3

Default: *0.55*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Compute the biomass forestry residual potential considering extra constraints.

## <span id="notes">NOTES</span>

## <span id="example">EXAMPLE</span>

## <span id="reference">REFERENCE</span>

## <span id="see-also">SEE ALSO</span>

*[r.green](r.green.html), [r.green.biomassfor](r.green.biomassfor.html)*

## <span id="authors">AUTHORS</span>

Francesco Geri, Pietro Zambelli, Sandro Sacchelli, Marco Ciolli

## SOURCE CODE

Available at: [r.green.biomassfor.recommended source code](https://github.com/OSGeo/grass-addons/tree/r.green/r.green.biomassfor/r.green.biomassfor.recommended) ([history](https://github.com/OSGeo/grass-addons/commits/r.green/r.green.biomassfor/r.green.biomassfor.recommended))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
