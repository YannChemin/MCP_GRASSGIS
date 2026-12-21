<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.evapo.senay*** - Actual evapotranspiration, method after Senay (2007)

## KEYWORDS

[Actual ET](Actual_ET.html), [evapotranspiration](topic_evapotranspiration.html), [Senay](keywords.html#Senay)

## SYNOPSIS

<div id="name">

**i.evapo.senay**  

</div>

**i.evapo.senay --help**  

<div id="synopsis">

**i.evapo.senay** \[-**edb**\] **temperature**=*name* **albedo**=*name* **elevation**=*name* \[**latitude**=*name*\] \[**dayofyear**=*name*\] \[**transmissivitysingleway**=*name*\] \[**waterdensity**=*float*\] \[**slope**=*name*\] \[**aspect**=*name*\] \[**atmosphericemissivity**=*float*\] \[**airtemperature**=*name*\] \[**surfaceemissivity**=*name*\] **ndvi**=*name* \[**diurnaletpotential**=*name*\] **output**=*name* \[**evapfr**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
ET Potential Map as input (By-Pass creation of one)

**-d**  
Slope/Aspect correction

**-b**  
Net Radiation Bandara (1998), generic Longwave calculation, need apparent atmospheric emissivity, Air temperature and surface emissivity inputs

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

**temperature**=*name* **\[required\]**  
Name of the temperature layer \[Degree Kelvin\]

**albedo**=*name* **\[required\]**  
Name of the Albedo layer \[0.0-1.0\]

**elevation**=*name* **\[required\]**  
Name of the elevation layer \[m\]

**latitude**=*name*  
Name of the degree latitude layer \[dd.ddd\]

**dayofyear**=*name*  
Name of the Day of Year layer \[0.0-366.0\]

**transmissivitysingleway**=*name*  
Name of the single-way transmissivity layer \[0.0-1.0\]

**waterdensity**=*float*  
Value of the density of fresh water ~\[1000-1020\]

Default: *1005.0*

**slope**=*name*  
Name of the Slope layer ~\[0-90\]

**aspect**=*name*  
Name of the Aspect layer ~\[0-360\]

**atmosphericemissivity**=*float*  
Value of the apparent atmospheric emissivity (Bandara, 1998 used 0.845 for Sri Lanka)

**airtemperature**=*name*  
Name of the Air Temperature layer \[Kelvin\], use with -b

**surfaceemissivity**=*name*  
Name of the Surface Emissivity layer \[-\], use with -b

**ndvi**=*name* **\[required\]**  
Name of the NDVI layer \[-\]

**diurnaletpotential**=*name*  
Name of the ET Potential layer \[mm/day\]

**output**=*name* **\[required\]**  
Name of the output Actual ET layer

**evapfr**=*name*  
Name of the output evaporative fraction layer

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

*i.evapo.senay* Calculates the diurnal actual evapotranspiration after Senay (2007). This is converting all Net radiation from the diurnal period into ET, then uses Senay equation for evaporative fraction.

It takes input maps of Albedo, surface skin temperature, latitude, day of year, single-way transmissivity and takes input value of the density of fresh water.

DEM is used for calculating min and max temperature for Senay equation.

The "-s" flag permits output map of evaporative fraction from Senay.

## <span id="notes">NOTES</span>

If you are trying to map irrigated crops, and you know there is at least one crop pixel that is evapotranspiring at maximum (ETa=ETpot), then read this.

*i.evapo.senay* is highly dependent on the wet pixel being the lowest temperature in the crop pixels to work for non water stressed crops, force it that way, even if it breaks non crop areas. I suggest you reduce your region to the irrigation system boundaries, checking that it includes a bit of dry area for the hot/dry pixel.

Since it is a direct relationship to LST, evaporative fraction can be very sensitive to the kind of pixel sample you feed it with.

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html), [i.albedo](https://grass.osgeo.org/grass-stable/manuals/i.albedo.html), [i.eb.eta](https://grass.osgeo.org/grass-stable/manuals/i.eb.eta.html), [i.eb.evapfr](https://grass.osgeo.org/grass-stable/manuals/i.eb.evapfr.html), [i.evapo.potrad](i.evapo.potrad.html)*

## <span id="references">REFERENCES</span>

- Senay 2007

Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/books/evapotranspiration-remote-sensing-and-modeling/a-distributed-benchmarking-framework-for-actual-et-models), [DOI: 10.5772/23571](https://doi.org/10.5772/23571))

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, The Philippines.

## SOURCE CODE

Available at: [i.evapo.senay source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.evapo.senay) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.evapo.senay))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
