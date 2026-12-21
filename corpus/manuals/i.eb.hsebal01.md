<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.hsebal01*** - Computes sensible heat flux iteration SEBAL 01.

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [soil moisture](keywords.html#soil%20moisture), [evaporative fraction](keywords.html#evaporative%20fraction), [SEBAL](keywords.html#SEBAL)

## SYNOPSIS

<div id="name">

**i.eb.hsebal01**  

</div>

**i.eb.hsebal01 --help**  

<div id="synopsis">

**i.eb.hsebal01** \[-**ac**\] **netradiation**=*name* **soilheatflux**=*name* **aerodynresistance**=*name* **temperaturemeansealevel**=*name* **vapourpressureactual**=*name* **frictionvelocitystar**=*float* \[**row_wet_pixel**=*float*\] \[**column_wet_pixel**=*float*\] \[**row_dry_pixel**=*float*\] \[**column_dry_pixel**=*float*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Automatic wet/dry pixel (careful!)

**-c**  
Dry/Wet pixels coordinates are in image projection, not row/col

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

**netradiation**=*name* **\[required\]**  
Name of instantaneous net radiation raster map \[W/m2\]

**soilheatflux**=*name* **\[required\]**  
Name of instantaneous soil heat flux raster map \[W/m2\]

**aerodynresistance**=*name* **\[required\]**  
Name of roughness length raster map \[m\] (NOTE: despite the option key name, this is z0m, not aerodynamic resistance - confirmed from how the code actually uses it, e.g. log(5/z0m) terms; key name kept for backward compatibility)

**temperaturemeansealevel**=*name* **\[required\]**  
Name of altitude corrected surface temperature raster map \[K\]

**vapourpressureactual**=*name* **\[required\]**  
Name of the actual vapour pressure (e_act) map \[KPa\]

**frictionvelocitystar**=*float* **\[required\]**  
Value of the height independent friction velocity (u\*) \[m/s\]

Default: *0.32407*

**row_wet_pixel**=*float*  
Row value of the wet pixel

**column_wet_pixel**=*float*  
Column value of the wet pixel

**row_dry_pixel**=*float*  
Row value of the dry pixel

**column_dry_pixel**=*float*  
Column value of the dry pixel

**output**=*name* **\[required\]**  
Name for output sensible heat flux raster map \[W/m2\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.hsebal01* will calculate the sensible heat flux map (h0), given both maps of Net Radiation and soil Heat flux (Rn, g0) at instantaneous time, the surface roughness (z0m), a map of the altitude corrected temperature (t0dem), a point data of the frictional velocity (u\*), a value of actual vapour pressure (ea\[KPa\]) and the (x,y) pairs for wet and dry pixels. Full process will need those:

- *i.vi*, *i.albedo*, *r.latlong*, *i.emissivity*
- *i.evapo.potrad* (GRASS Addon)
- *i.eb.netrad*, *i.eb.soilheatflux*, *i.eb.hsebal01*
- *i.eb.evapfr*, *i.eb.eta*

(for time integration: *i.evapo.time_integration*)

*i.eb.hsebal01* performs the computation of *sensible heat flux* \[W/m2\] after Bastiaanssen, 1995 in \[1\], used in this form in 2001 by \[2\]. Implemented in this code in \[3\].

## <span id="notes">NOTES</span>

- z0m can be alculated by *i.eb.z0m* or *i.eb.z0m0* (GRASS Addons).
- ea can be calculated with standard meteorological data.  
  eoTmin=0.6108\*EXP(17.27\*Tmin/(Tmin+237.3))  
  eoTmax=0.6108\*EXP(17.27\*Tmax/(Tmax+237.3))  
  ea=(RH/100)/((eoTmin+eoTmax)/2)
- t0dem = surface temperature + (altitude \* 0.627 / 100)

## <span id="references">REFERENCES</span>

\[1\] Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. ([PDF](https://edepot.wur.nl/206553))

\[2\] Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11,2004.

\[3\] Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 2009, 1, 445-465. ([PDF](https://doi.org/10.3390/rs1030445))

\[4\] Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/chapters/26115))

## <span id="see-also">SEE ALSO</span>

*[i.eb.soilheatflux](i.eb.soilheatflux.html), [i.eb.evapfr](i.eb.evapfr.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, Los Banos, The Philippines.

Contact: [Yann Chemin](mailto:yann.chemin@gmail.com)

## SOURCE CODE

Available at: [i.eb.hsebal01 source code](https://github.com/OSGeo/grass/tree/main/imagery/i.eb.hsebal01) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.eb.hsebal01))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
