<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.soilheatflux*** - Soil heat flux approximation (Bastiaanssen, 1995).

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [soil heat flux](keywords.html#soil%20heat%20flux), [SEBAL](keywords.html#SEBAL)

## SYNOPSIS

<div id="name">

**i.eb.soilheatflux**  

</div>

**i.eb.soilheatflux --help**  

<div id="synopsis">

**i.eb.soilheatflux** \[-**r**\] **albedo**=*name* **ndvi**=*name* **temperature**=*name* **netradiation**=*name* **localutctime**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
HAPEX-Sahel empirical correction (Roerink, 1995)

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
Name of Surface temperature raster map \[K\]

**netradiation**=*name* **\[required\]**  
Name of Net Radiation raster map \[W/m2\]

**localutctime**=*name* **\[required\]**  
Name of time of satellite overpass raster map \[local time in UTC\]

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.soilheatflux* calculates the soil heat flux approximation (g0) after Bastiaanssen (1995). The main reference for implementation is Alexandridis, 2009. It takes input of Albedo, NDVI, Surface Skin temperature, Net Radiation (see *r.sun*), time of satellite overpass, and a flag for the Roerink empirical modification from the HAPEX-Sahel experiment. The "time of satellite overpass" map can be obtained as follows:

- MODIS: a related sub dataset is included in each HDF file, and simply to be imported as a raster map;
- Landsat: to be generated as map from the overpass time stored in the metadata file (given in Greenwich Mean Time - GMT), see below.

For Landsat, the overpass map can be computed by using a two-step method:

<div class="code">

    # 1) extract the overpass time in GMT from metadata file

    i.landsat.toar -p input=dummy output=dummy2 \
       metfile=LC81250452013338LGN00_MTL.txt lsatmet=time
    # ... in this example approx. 03:12am GMT

    # 2) create map for computational region of Landsat scene
    g.region rast=LC81250452013338LGN00_B4 -p
    r.mapcalc "overpasstime = 3.211328"

</div>

## <span id="references">REFERENCES</span>

Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. ([PDF](https://edepot.wur.nl/206553))

Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11,2004.

Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 2009, 1, 445-465. ([PDF](https://doi.org/10.3390/rs1030445))

Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/chapters/26115))

## <span id="see-also">SEE ALSO</span>

*[r.sun](r.sun.html), [i.albedo](i.albedo.html), [i.emissivity](i.emissivity.html), [i.eb.hsebal01](i.eb.hsebal01.html), [i.eb.evapfr](i.eb.evapfr.html) [i.landsat.toar](i.landsat.toar.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, Asian Institute of Technology, Thailand

## SOURCE CODE

Available at: [i.eb.soilheatflux source code](https://github.com/OSGeo/grass/tree/main/imagery/i.eb.soilheatflux) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.eb.soilheatflux))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
