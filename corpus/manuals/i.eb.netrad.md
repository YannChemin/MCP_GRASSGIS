<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.netrad*** - Net radiation approximation (Bastiaanssen, 1995).

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [net radiation](keywords.html#net%20radiation), [SEBAL](keywords.html#SEBAL)

## SYNOPSIS

<div id="name">

**i.eb.netrad**  

</div>

**i.eb.netrad --help**  

<div id="synopsis">

**i.eb.netrad** **albedo**=*name* **ndvi**=*name* **temperature**=*name* **localutctime**=*name* **temperaturedifference2m**=*name* **emissivity**=*name* **transmissivity_singleway**=*name* **dayofyear**=*name* **sunzenithangle**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**albedo**=*name* **\[required\]**  
Name of albedo raster map \[0.0;1.0\]

**ndvi**=*name* **\[required\]**  
Name of NDVI raster map \[-1.0;+1.0\]

**temperature**=*name* **\[required\]**  
Name of surface temperature raster map \[K\]

**localutctime**=*name* **\[required\]**  
Name of time of satellite overpass raster map \[local time in UTC\]

**temperaturedifference2m**=*name* **\[required\]**  
Name of the difference map of temperature from surface skin to about 2 m height \[K\]

**emissivity**=*name* **\[required\]**  
Name of the emissivity map \[-\]

**transmissivity_singleway**=*name* **\[required\]**  
Name of the single-way atmospheric transmissivitymap \[-\]

**dayofyear**=*name* **\[required\]**  
Name of the Day Of Year (DOY) map \[-\]

**sunzenithangle**=*name* **\[required\]**  
Name of the sun zenith angle map \[degrees\]

**output**=*name* **\[required\]**  
Name of the output net radiation layer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.netrad* calculates the net radiation at the time of satellite overpass, the way it is in the SEBAL model of Bastiaanssen (1995). It takes input of Albedo, NDVI, Surface Skin temperature, time of satellite overpass, surface emissivity, difference of temperature from surface skin and about 2 m height (dT), instantaneous satellite overpass single-way atmospheric transmissivity (tsw), Day of Year (DOY), and sun zenith angle.

## <span id="notes">NOTES</span>

In the old methods, dT was taken as flat images (dT=5.0), if you don't have a dT map from ground data, you would want to try something in this line, this is to calculate atmospherical energy balance. In the same way, a standard tsw is used in those equations. Refer to `r_net.c` for that and for other non-used equations, but stored in there for further research convenience.

## <span id="todo">TODO</span>

Add more explanations.

## <span id="references">REFERENCES</span>

- Bastiaanssen, W.G.M., 1995. Regionalization of surface flux densities and moisture indicators in composite terrain; a remote sensing approach under clear skies in mediterranean climates. PhD thesis, Wageningen Agricultural Univ., The Netherland, 271 pp. ([PDF](https://edepot.wur.nl/206553))
- Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/chapters/26115))

## <span id="see-also">SEE ALSO</span>

*[i.eb.soilheatflux](i.eb.soilheatflux.html), [i.eb.hsebal01](i.eb.hsebal01.html), [i.albedo](i.albedo.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, The Philippines

## SOURCE CODE

Available at: [i.eb.netrad source code](https://github.com/OSGeo/grass/tree/main/imagery/i.eb.netrad) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.eb.netrad))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
