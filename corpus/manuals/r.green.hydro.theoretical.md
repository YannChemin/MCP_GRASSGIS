<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.green.hydro.theoretical*** - Calculate the hydropower energy potential for each basin starting from discharge and elevation data. If existing plants are available it computes the potential installed power in the available part of the rivers.

## KEYWORDS

[raster](raster.html), [hydropower](topic_hydropower.html), [renewable energy](keywords.html#renewable%20energy)

## SYNOPSIS

<div id="name">

**r.green.hydro.theoretical**  

</div>

**r.green.hydro.theoretical --help**  

<div id="synopsis">

**r.green.hydro.theoretical** \[-**d**\] **elevation**=*name* **discharge**=*name* \[**rivers**=*name*\] \[**lakes**=*name*\] **threshold**=*string* \[**basins**=*name*\] \[**stream**=*name*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Debug with intermediate maps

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

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**discharge**=*name* **\[required\]**  
Name of input river discharge raster map \[m3/s\]

**rivers**=*name*  
Name of input vector map

Name of river network input vector map

**lakes**=*name*  
Name of input vector map

Name of lakes input vector map

**threshold**=*string* **\[required\]**  
Minimum size of exterior watershed basin

Default: *0*

**basins**=*name*  
Name of basin map obtained by r.watershed

**stream**=*name*  
Name of stream map obtained by r.watershed

**output**=*name* **\[required\]**  
Name of output vector map with basin potential \[MWh\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#explanation" class="toc">EXPLANATION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.green.hydro.theoretical* calculates for each basin the theoretical maximum hydropower energy potential based on the input raster files with discharge data along a river network and digital terrain elevation models of the considered region.  
If there are already existing plants, the function computes the potential installed power in the available parts of the rivers.  
This module returns two output vector maps with the available river segments and the optimal position of the plants with their potential maximum powers, intakes and restitutions.  
In this module the output is the theoretical maximum hydropower energy that can be converted in the ideal case without considering the efficiency of energy transformation.  
  

## <span id="notes">NOTES</span>

The required inputs are the elevation raster map, the river discharge raster map and the value for the minimum size of the exterior watershed basin.  
You can optionally add vector maps of existing river networks and lakes that will be considered in the calculation and make the output more realistic.  
Instead of the minimum size of the exterior watershed basin you can also enter the basin and stream maps created by r.watershed.  
  

## <span id="explanation">EXPLANATION</span>

The maximum potential hydropower establishes the theoretical maximum of energy that the study basin can produce assuming that all water resources are used to produce energy.  
In real life this situation does not arise, because of environmental flows, other water uses and economic cost analysis.  
  
The underlying methods of calculation explained below are based on the considerations and formulas used in the article "A GIS-based assessment of maximum potential hydropower production in La Plata Basin under global changes" written by M. Peviani, I. Popescu, L. Brandimarte, J.Alterach and P. Cuya.  
  
The maximum potential hydropower at subbasin scale can be computed as the sum of two components:  
  
- upstream subbasin potential           - subbasin own potential  
  
According to the general schematization in the figure below, point A is the closure point of the upstream subbasins (named UPSTREAM 1, UPSTREAM 2 and UPSTREAM 3).  
The three rivers belonging to the three upstream basins merge into the common river of the downstream basin in point A (named Upstreamclosure point).  
The downstream basin is bounded by the two closure points A and B.  
The scheme divides the subbasins in upper portions, whose energy production is only given by their own potential and a lower portion, whose energy production is the sum of the two components, own potential and the potential given by the flow coming from the upper portions.  
  

![structure](r_green_hydro_theoretical_streams.png)  
  
Subbasin scheme to calculate maximum potential hydropower

  
  
The maximum potential hydropower for the upstream subbasins is given by the energy formula applied to the upstream inflows:  
  

*E<sub>own_max</sub> = conv \* g \* η \* Q<sub>up_hydro</sub> \* (H<sub>mean</sub> - H<sub>closure</sub>)*  

> <span class="small">where conv is the adimensional conversion factor to calculate energy in GWh (conv = 0.00876);  
> g is a gravity constant (9.81 m/s<sup>2</sup>);  
> η is the overall electrical efficiency;  
> Q<sub>up_hydro</sub> is the mean annual discharge at the closure section for the upstream subbasin;  
> H<sub>mean</sub> is the mean elevation of the upstream subbasin calculated from the hypsographic curve, using the statistical tool of Arc-GIS;  
> H<sub>closure</sub> is the elevation at the closure point (point A in the figure);</span>  
>   

The downstream lower subbasin (between point A and B in the figure) has both energy components: the potential from the upstream subbasins and its own potential. The own potential is calculated taking into account the discharge coming from the sides of the downstream lower subbasin and the difference between the elevation of the lower subbasin and the elevation at the closure point (point B in the figure):  
  

*E<sub>own_max</sub> = conv \* g \* η \* Q<sub>aff</sub> \* (H<sub>mean</sub> - H<sub>closure</sub>)*  

> <span class="small">where Q<sub>aff</sub> is the afferent discharge (own lower subbasin discharge). The afferent discharge is the difference of the discharge observed at the closure section (point B in the figure) and the sum of the upstream discharges;  
> H<sub>mean</sub> is the elevation of lower subbasin;  
> H<sub>closure</sub> is the elevation at closure point (point B in the figure);</span>  
>   

The upstream component to the potential of the downstream lower subbasin is calculated taking into account the discharge coming from the upstream subbasins and the difference between the elevation of the upstream closure point (point A in the figure) and the elevation at the basin closure (point B in the figure):  
  

*E<sub>up_max</sub> = conv \* g \* η \* ∑Q<sub>up_hydro</sub> \* (H<sub>up_closure</sub> - H<sub>closure</sub>)*  

> <span class="small">where Q<sub>up_hydro</sub> is the sum of the mean annual discharges coming from the upstream subbasins;  
> H<sub>up_closure</sub> is the elevation at the upstream closure point (point A in the figure);  
> H<sub>closure</sub> is the elevation at closure point (point B in the figure);</span>  
>   

The total maximum hydropower potential of the overall given basin is the sum of the different contributions computed at the subbasin level:  
  

*E<sub>total_max</sub> = E<sub>own_max</sub> + E<sub>up_max</sub>*  
  

## <span id="examples">EXAMPLES</span>

**EXAMPLE 1**  
  
This example is based on the case-study of the Gesso and Vermenagna valleys located in the Piedmont Region, in South-West Italy, close to the Italian and French border.  
  
In the map below you can see the input files elevation and natural discharge.  
  

  
![input](r_green_hydro_theoretical_input.png)  
  
input raster map with elevation and natural discharge

  
  
For a faster run of this example, the input maps elevation and discharge are limited to the section that can be modified by r.green.hydro.theoretical using the code  
r.mask vector=boundary.  
  
To create the map of this example, you can type in the following code in the command console or if you prefer you can only type in the main function r.green.hydro.theoretical in the console and specify the other parameters of the code like elevation or discharge by using the graphical user interface.  

<div class="code">

    r.green.hydro.theoretical elevation=elevation discharge=naturaldischarge rivers=streams lakes=lakes basins=basin stream=stream output=out

</div>

  
In the map below, you can see the output vector map with the basin potential.  
  

  
![output park](r_green_hydro_theoretical_output.png)  
  
output vector map with basin potential

  
  

## <span id="see-also">SEE ALSO</span>

*[r.green.hydro.discharge](r.green.hydro.discharge.html)  
[r.green.hydro.delplants](r.green.hydro.delplants.html)  
[r.green.hydro.optimal](r.green.hydro.optimal.html)  
[r.green.hydro.recommended](r.green.hydro.recommended.html)  
[r.green.hydro.structure](r.green.hydro.structure.html)  
[r.green.hydro.technical](r.green.hydro.technical.html)  
[r.green.hydro.financial](r.green.hydro.financial.html)  
*

## <span id="authors">AUTHORS</span>

Giulia Garegnani (Eurac Research, Bolzano, Italy), Manual written by Sabrina Scheunert.  

## SOURCE CODE

Available at: [r.green.hydro.theoretical source code](https://github.com/OSGeo/grass-addons/tree/r.green/r.green.hydro/r.green.hydro.theoretical) ([history](https://github.com/OSGeo/grass-addons/commits/r.green/r.green.hydro/r.green.hydro.theoretical))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
