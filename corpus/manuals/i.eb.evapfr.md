<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.evapfr*** - Computes evaporative fraction and root zone soil moisture.

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [soil moisture](keywords.html#soil%20moisture), [evaporative fraction](keywords.html#evaporative%20fraction), [SEBAL](keywords.html#SEBAL)

## SYNOPSIS

<div id="name">

**i.eb.evapfr**  

</div>

**i.eb.evapfr --help**  

<div id="synopsis">

**i.eb.evapfr** \[-**m**\] **netradiation**=*name* **soilheatflux**=*name* **sensibleheatflux**=*name* **evaporativefraction**=*name* \[**soilmoisture**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Root zone soil moisture output (Makin, Molden and Bastiaanssen, 2001)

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
Name of Net Radiation raster map \[W/m2\]

**soilheatflux**=*name* **\[required\]**  
Name of soil heat flux raster map \[W/m2\]

**sensibleheatflux**=*name* **\[required\]**  
Name of sensible heat flux raster map \[W/m2\]

**evaporativefraction**=*name* **\[required\]**  
Name for output evaporative fraction raster map

**soilmoisture**=*name*  
Name for output root zone soil moisture raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.evapfr* calculates the evaporative fraction after Bastiaanssen 1995. The main implementation follows Alexandridis et al. (2009). The module takes as input the net radiation (see *r.sun*, *i.eb.netrad*), soil heat flux (see *i.eb.soilheatflux*) and sensible heat flux (see *i.eb.hsebal01*). A flag adds a root zone empirical soil moisture output from the article of Bastiaanssen, et al. (2000).

## <span id="references">REFERENCES</span>

Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. ([PDF](https://edepot.wur.nl/206553))

Bastiaanssen, W.G.M., Molden, D.J., Makin, I.W., 2000. Remote sensing for irrigated agriculture: examples from research and possible applications. Agricultural water management 46.2: 137-155.

Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11.

Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C., 2009. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 1, 445-465. ([PDF](https://doi.org/10.3390/rs1030445))

Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/chapters/26115))

## <span id="see-also">SEE ALSO</span>

*[i.eb.hsebal01](i.eb.hsebal01.html), [i.eb.netrad](i.eb.netrad.html), [i.eb.soilheatflux](i.eb.soilheatflux.html), [r.sun](r.sun.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, Asian Institute of Technology, Thailand

## SOURCE CODE

Available at: [i.eb.evapfr source code](https://github.com/OSGeo/grass/tree/main/imagery/i.eb.evapfr) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.eb.evapfr))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
