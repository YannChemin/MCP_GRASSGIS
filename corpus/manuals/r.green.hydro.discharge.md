<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.green.hydro.discharge*** - Calculate average natural discharge and minimum flow following regional law an

## KEYWORDS

[raster](raster.html), [hydropower](topic_hydropower.html), [renewable energy](keywords.html#renewable%20energy)

## SYNOPSIS

<div id="name">

**r.green.hydro.discharge**  

</div>

**r.green.hydro.discharge --help**  

<div id="synopsis">

**r.green.hydro.discharge** \[-**dfp**\] \[**q_spec**=*name*\] **q_river**=*name* \[**k_b**=*name*\] \[**k_n**=*name*\] \[**rain**=*name*\] \[**k_matrix**=*name*\] \[**m_matrix**=*name*\] \[**a_matrix**=*name*\] \[**mfd**=*name*\] \[**a_river**=*name*\] **elevation**=*name* \[**river**=*name*\] \[**lakes**=*name*\] **streams**=*name* \[**corr_fact**=*name*\] \[**env_area**=*name*\] **threshold**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Debug with intermediate maps

**-f**  
compute the discharge in the river with q_spec=flow map

**-p**  
compute the discharge in the river with q_spec computed as see manual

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

**q_spec**=*name*  
Name of the specific discharge \[l/s/km2\]

**q_river**=*name* **\[required\]**  
Name of raster map with the discharge along river \[m3/s\]

**k_b**=*name*  
Name of raster map with kb parameter

**k_n**=*name*  
Name of raster map with kn parameter

**rain**=*name*  
Name of the specific with rain \[mm\]

**k_matrix**=*name*  
Name of k area map with k parameter

**m_matrix**=*name*  
Name of M area map with M parameter

**a_matrix**=*name*  
Name of A area map with A parameter

**mfd**=*name*  
Name of raster map with minimum flow along the river \[m3/s\]

**a_river**=*name*  
Name of raster map with area of the basin along the river \[m2\]

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**river**=*name*  
Name of river network

Or data source for direct OGR access

**lakes**=*name*  
Name of lakes network

Or data source for direct OGR access

**streams**=*name* **\[required\]**  
Name of the new stream network

**corr_fact**=*name*  
Name of corrective factors area map for environmental flow

**env_area**=*name*  
Name of area with environmental restriction

**threshold**=*float* **\[required\]**  
Minimum size of exterior watershed basin

Default: *100000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.green.hydro.discharge* calculates the average natural discharge and the minimum flow discharge according to regional laws.

## <span id="notes">NOTES</span>

The natural discharge is the discharge of the streams which doesn't consider the existing power plants and the other structures exploiting the water of the river.  
The Minimal Flow Discharge (MFD) is the amount of water which has to remain in the river to preserve the ecosystems. The legislation differs in each region. The MFD can be considered as a percentage of the current discharge, which is the discharge of the river considering the structures exploiting the water. The current discharge is often considered as the mean annual discharge.  
  
However, a percentage of the current discharge cannot define precisely the MFD and each region has a different method to define it. For the moment, this module only considers the legislation applied on Piave basin in the Veneto region. New tabs with the legislation of other regions could be added.  
  
The module computes two raster maps : the natural discharge and the MFD. On Piave basin, the natural discharge can be computed thanks to the input raster map with the values of specific discharge, and the MFD is calculated thanks to this formula :  
  

Q<sub>MFD</sub> = ( K<sub>b</sub> + K<sub>n</sub> ) \* 177 \* S<sup>0.85</sup> \* Q<sub>spec</sub> \* 10<sup>-6</sup>  

> where K<sub>b</sub> is the biological criticality index,  
> K<sub>n</sub> is the naturalistic criticality index,  
> S is the catchment area, in km<sup>2</sup>,  
> Q<sub>spec</sub> is the specific flow-rate per unit area of the catchment, in l/(s.km<sup>2</sup>)  

K<sub>b</sub> is typically within the range of 1-1.6; higher values are chosen for a river whose aquatic ecosystem is considered to be of a particular environmental value.  
K<sub>n</sub> is typically within the range of 0-0.6; higher values of such index are used for basins having a particular naturalistic value, for instance national parks.  
The values of K<sub>b</sub> and K<sub>n</sub> are imposed by the Piave River Catchment Authority (PRCA). They have different values depending on homogeneous segments which can be found in a table made by the PRCA. Also the values of Q<sub>spec</sub> depend on the area and are available in such a table.  
  
Thanks to three raster maps respectively with the values of K<sub>b</sub>, K<sub>n</sub> and Q<sub>spec</sub>, and also the elevation raster map and the streams vector map, the module creates the two raster maps with the values of MFD and average natural discharge.

## <span id="example">EXAMPLE</span>

This example is based on the case-study of Mis valley in Belluno province, Veneto, Italy.  
  
Here is the map of the Mis valley with colored areas to define the K<sub>n</sub>, K<sub>b</sub> and Q<sub>spec</sub> values.

![input](r.green.hydro.discharge_input.png)  
Picture which gathers the input raster maps with K<sub>n</sub>, K<sub>b</sub> and Q<sub>spec</sub> values

  
  
According to the legislation for the Piave basin explained above, the legal values for the Mis valley are :  
K<sub>n</sub> = 0.4 in the whole region (yellow and red zones)  
K<sub>b</sub> = 1.4 in the yellow zone and 1.6 in the red zone  
Q<sub>spec</sub> = 44 l/(s.km<sup>2</sup>) in the yellow zone and 43 l/(s.km<sup>2</sup>) elsewhere (red and white zones)  
  
These values are put in three different raster maps : q_spec, k_b and k_n.  
Here is the code used to create the raster maps with the MFD and the natural discharge. The basins are considered with a threshold of 10000 m.  
  

<div class="code">

    r.green.hydro.discharge q_spec=q_spec output_q_river=discharge k_b=k_b k_n=k_n output_mfd=mfd elevation=elevation output_streams=streams threshold=100000

</div>

  
  
The following picture gathers the two output raster maps mfd and discharge which look like each other (yellow background with colored points following the river and containing the values of discharge). For a better understanding, the following picture also shows the border of the Mis valley and the streams.  
  

![output](r.green.hydro.discharge_output.png)  
Picture which gathers the output raster maps with valued of MFD and natural discharge, also showing the vector maps with the borders and streams of Mis valley

  
  
The white point is queried in GRASS to know the values of MFD and natural discharge. The following picture shows these values in m<sup>3</sup>/s.  
  

![table](r.green.hydro.discharge_output_table.png)  
Values of MFD and natural discharge (in m<sup>3</sup>/s) at the white point

  
  

## <span id="see-also">SEE ALSO</span>

*[r.green.hydro.delplants](r.green.hydro.delplants.html)  
[r.green.hydro.theoretical](r.green.hydro.theoretical.html)  
[r.green.hydro.optimal](r.green.hydro.optimal.html)  
[r.green.hydro.recommended](r.green.hydro.recommended.html)  
[r.green.hydro.structure](r.green.hydro.structure.html)  
[r.green.hydro.technical](r.green.hydro.technical.html)  
[r.green.hydro.financial](r.green.hydro.financial.html)  
*

## <span id="reference">REFERENCE</span>

*Allegato alla delibera n. 4/2004 del Comitato Istituzionale del 3 marzo 2004  
Piano stralcio per la gestione delle risorse idriche del bacino del Piave - Misure di Salvaguardia*  
from Autorità di bacino dei fiumi Isonzo, Tagliamento, Livenza, Piave, Brenta-Bacchiglione

## <span id="authors">AUTHORS</span>

Giulia Garegnani (Eurac Research, Bolzano, Italy), Sara Biscaini (University of Trento, Italy), manual written by Julie Gros.

## SOURCE CODE

Available at: [r.green.hydro.discharge source code](https://github.com/OSGeo/grass-addons/tree/r.green/r.green.hydro/r.green.hydro.discharge) ([history](https://github.com/OSGeo/grass-addons/commits/r.green/r.green.hydro/r.green.hydro.discharge))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
