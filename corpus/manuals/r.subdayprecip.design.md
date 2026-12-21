<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.subdayprecip.design*** - Computes subday design precipitation totals.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [precipitation](keywords.html#precipitation)

## SYNOPSIS

<div id="name">

**r.subdayprecip.design**  

</div>

**r.subdayprecip.design --help**  

<div id="synopsis">

**r.subdayprecip.design** **map**=*name* **return_period**=*name*\[,*name*,...\] **rainlength**=*integer* \[**area_size**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**map**=*name* **\[required\]**  
Vector map of location under analysis

Or data source for direct OGR access

**return_period**=*name\[,*name*,...\]* **\[required\]**  
Rainfall raster maps of required return period

**rainlength**=*integer* **\[required\]**  
Design rainfall length in minutes

Options: *0-1439*

**area_size**=*float*  
Maximum area size to be processed (in km2, -1 for no limit)

Default: *20*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
  - <a href="#acknowledgement" class="toc">Acknowledgement</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.subdayprecip.design* computes subday design precipitation totals based on Hradek's method of reduction of daily maximums to chosen duration.

The tool uses methods of zonal statistics to compute average values of 24 hours precipitation amounts of specified return period for a provided area or a spot. Rasters of daily maxima were derived from statistics published by Samaj et al. in 1985, which were based on precipitation series observed in 1901-1980. Calculated average value (in millimeters) is then reduced to the chosen length of design rain event.

## <span id="notes">NOTES</span>

Subday design precipitation series are important for hydrological modelling and soil erosion problems in a small catchment scale when designing common measures for promoting water retention, landscape drainage systems, flood mitigation measures etc.

First automatization has been implemented by well-known method which is based on reduction of 24 hours design precipitation to shorter time. GIS can used for spatial supervised classification of point values of specified return periods (2, 10, 20, 50 and 100 years).

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td><img src="r_subdayprecip_design_basin.png" /></td>
<td><img src="r_subdayprecip_design_h_rast.png" /></td>
</tr>
<tr class="even">
<td><em>Figure: Basins (in orange) with orthophoto<br />
on background</em></td>
<td><em>Figure: Return periods (2, 10, 20, 50 years)<br />
in the area of the Czech Republic</em></td>
</tr>
</tbody>
</table>

![](r_subdayprecip_design_result.png)

*Figure: IV.order basins colored by mean H_N2T60 value (in millimeters)*

## <span id="example">EXAMPLE</span>

<div class="code">

    r.subdayprecip.design map=basin return_period=N2,N5,N10,N20 rainlength=60

</div>

## <span id="references">REFERENCES</span>

- Landa M., Kavka P., Strouhal L. (2015). [A GIS tool for reduction day precipitation to subday](https://web.archive.org/web/20170525233617/http://geomatica.como.polimi.it/workbooks/n12/) ([poster](https://www.geolab.polimi.it/wp-content/uploads/GW12_FOSS4G-eu15.pdf#page=743))
- Tomasu M. (2013). [Tvorba nastoje pro sestaveni kratkodobych navrhovych destu na zaklade rizene interpolace a redukce](https://geo.fsv.cvut.cz/proj/bp/2013/martin-tomasu-bp-2013.pdf) (in Czech)
- Torfs, P. J. J. F., Horacek, S., & Rakovec, O. (2010). Chimera, a framework for conceptual modelling using analytical sensitives to parameters: implementation and application to PDM model.
- Sokol, Z., & Bliznak, V. (2009). Areal distribution and precipitation-altitude relationship of heavy short-term precipitation in the Czech Republic in the warm part of the year. Atmospheric Research, 94(4), 652-662.

### <span id="acknowledgement">Acknowledgement</span>

This work has been supported by the [research project QJ1520265](https://rain.fsv.cvut.cz) - "Variability of Short-term Precipitation and Runoff in Small Czech Drainage Basins and its Influence on Water Resources Management".

## <span id="see-also">SEE ALSO</span>

*[v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html), [v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html)*

## <span id="author">AUTHOR</span>

Martin Landa, GeoForAll (OSGeoREL) Lab, Czech Technical University in Prague, Czech Republic  
The module is inspired by Python script developed for Esri ArcGIS platform by M. Tomasu in 2013.

## SOURCE CODE

Available at: [r.subdayprecip.design source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.subdayprecip.design) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.subdayprecip.design))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
