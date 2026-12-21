<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.biomass*** - Computes biomass growth, precursor of crop yield calculation.

## KEYWORDS

[imagery](imagery.html), [biomass](topic_biomass.html), [FPAR](keywords.html#FPAR), [yield](keywords.html#yield)

## SYNOPSIS

<div id="name">

**i.biomass**  

</div>

**i.biomass --help**  

<div id="synopsis">

**i.biomass** **fpar**=*name* **lightuse_efficiency**=*name* **latitude**=*name* **dayofyear**=*name* **transmissivity_singleway**=*name* **water_availability**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**fpar**=*name* **\[required\]**  
Name of fPAR raster map

**lightuse_efficiency**=*name* **\[required\]**  
Name of light use efficiency raster map (UZB:cotton=1.9)

**latitude**=*name* **\[required\]**  
Name of degree latitude raster map \[dd.ddd\]

**dayofyear**=*name* **\[required\]**  
Name of Day of Year raster map \[1-366\]

**transmissivity_singleway**=*name* **\[required\]**  
Name of single-way transmissivity raster map \[0.0-1.0\]

**water_availability**=*name* **\[required\]**  
Value of water availability raster map \[0.0-1.0\]

**output**=*name* **\[required\]**  
Name for output daily biomass growth raster map \[kg/ha/d\]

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

*i.biomass* calculates the biomass growth for a day after \[1\]\[2\]. Input:

- fPAR, the modified Photosynthetic Active Radiation for crops.
- Light Use Efficiency \[0.0-1.0\], in Uzbekistan cotton is at 1.9 most of the time.
- Latitude \[0.0-90.0\], from *r.latlong*.
- DOY \[1-366\].
- Transmissivity of the atmosphere single-way \[0.0-1.0\], mostly around 0.7+ in clear sky.
- Water availability \[0.0-1.0\], possibly using direct output from *i.eb.evapfr*.

## <span id="notes">NOTES</span>

*i.biomass* can use the output of *i.eb.evapfr* directly as water availability input.

## <span id="todo">TODO</span>

Remove Latitude, DOY and Tsw from input and replace with a raster input compatible with *r.sun* output.

## <span id="references">REFERENCES</span>

\[1\] Bastiaanssen, W.G.M., Ali, S., 2002. A new crop yield forecasting model based on satellite measurements applied across the Indus Basin, Pakistan. Agriculture, Ecosystems and Environment, 94(3):321-340. ([PDF](https://edepot.wur.nl/206553))

\[2\] Chemin, Y., Platonov, A., Abdullaev, I., Ul-Hassan, M. 2005. Supplementing farm level water productivity assessment by remote sensing in transition economies. Water International. 30(4):513-521.

## <span id="see-also">SEE ALSO</span>

*[i.eb.evapfr](i.eb.evapfr.html), [r.latlong](r.latlong.html), [r.sun](r.sun.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, Bec de Mortagne, France

## SOURCE CODE

Available at: [i.biomass source code](https://github.com/OSGeo/grass/tree/main/imagery/i.biomass) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.biomass))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
