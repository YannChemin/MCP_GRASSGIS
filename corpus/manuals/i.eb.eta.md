<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.eta*** - Actual evapotranspiration for diurnal period (Bastiaanssen, 1995).

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [actual evapotranspiration](keywords.html#actual%20evapotranspiration), [SEBAL](keywords.html#SEBAL)

## SYNOPSIS

<div id="name">

**i.eb.eta**  

</div>

**i.eb.eta --help**  

<div id="synopsis">

**i.eb.eta** **netradiationdiurnal**=*name* **evaporativefraction**=*name* **temperature**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**netradiationdiurnal**=*name* **\[required\]**  
Name of the diurnal net radiation map \[W/m2\]

Default: *rnetday*

**evaporativefraction**=*name* **\[required\]**  
Name of the evaporative fraction map \[-\]

Default: *evapfr*

**temperature**=*name* **\[required\]**  
Name of the surface skin temperature \[K\]

Default: *tempk*

**output**=*name* **\[required\]**  
Name of the output actual evapotranspiration layer \[mm/d\]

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

*i.eb.eta* calculates the actual evapotranspiration (ETa ; mm/d) for diurnal period after \[1\], implemented in \[3\]. It takes input of Diurnal Net Radiation (see *r.sun*), evaporative fraction (see *i.eb.evapfr*) and surface skin temperature.

## <span id="notes">NOTES</span>

Full ETa processing will need those:

- *i.vi*, *i.albedo*, *r.latlong*, *i.emissivity*
- *i.evapo.potrad* (GRASS Addon)
- *i.eb.netrad*, *i.eb.soilheatflux*, *i.eb.hsebal01*
- *i.eb.evapfr*, *i.eb.eta*

(for time integration: *i.evapo.time_integration*)

For more details on the algorithms see \[1\]\[2\]\[3\]\[4\].

## <span id="references">REFERENCES</span>

\[1\] Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. ([PDF](https://edepot.wur.nl/206553))

\[2\] Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11,2004.

\[3\] Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 2009, 1, 445-465. ([PDF](https://doi.org/10.3390/rs1030445))

\[4\] Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/chapters/26115))

## <span id="see-also">SEE ALSO</span>

*[r.sun](r.sun.html), [i.eb.evapfr](i.eb.evapfr.html), [i.eb.netrad](i.eb.netrad.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, Asian Institute of Technology, Thailand

## SOURCE CODE

Available at: [i.eb.eta source code](https://github.com/OSGeo/grass/tree/main/imagery/i.eb.eta) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.eb.eta))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
