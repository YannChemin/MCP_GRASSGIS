<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.green.hydro.technical*** - Hydropower potential with technical constraints

## KEYWORDS

[raster](raster.html), [hydropower](topic_hydropower.html), [renewable energy](keywords.html#renewable%20energy)

## SYNOPSIS

<div id="name">

**r.green.hydro.technical**  

</div>

**r.green.hydro.technical --help**  

<div id="synopsis">

**r.green.hydro.technical** \[-**dc**\] **plant**=*name* **elevation**=*name* \[**plant_layer**=*string*\] \[**plant_column_plant_id**=*string*\] \[**plant_column_point_id**=*string*\] \[**plant_column_elevup**=*string*\] \[**plant_column_elevdown**=*string*\] \[**plant_column_discharge**=*string*\] \[**plant_column_power**=*string*\] **output_struct**=*name* \[**input_struct**=*name*\] **output_plant**=*name* \[**output_point**=*name*\] \[**ks_derivation**=*float*\] \[**velocity_derivation**=*float*\] \[**percentage_losses**=*float*\] \[**roughness_penstock**=*float*\] **turbine_folder**=*string* **turbine_list**=*string* \[**n**=*float*\] \[**efficiency_shaft**=*float*\] \[**efficiency_alt**=*float*\] \[**efficiency_transf**=*float*\] \[**ndigits**=*integer*\] \[**resolution**=*float*\] \[**contour**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Debug with intermediate maps

**-c**  
Clean vector lines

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

**plant**=*name* **\[required\]**  
Name of input vector map with segments of potential plants

Or data source for direct OGR access

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**plant_layer**=*string*  
Name of the vector map layer of the plants

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**plant_column_plant_id**=*string*  
Column name with the plant id

Default: *plant_id*

**plant_column_point_id**=*string*  
Column name with the point id

Default: *cat*

**plant_column_elevup**=*string*  
Column name with the elevation value at the intake (upstream) \[m\]

Default: *elev_up*

**plant_column_elevdown**=*string*  
Column name with the elevation value at the restitution (downstream) \[m\]

Default: *elev_down*

**plant_column_discharge**=*string*  
Column name with the discharge values \[m3/s\]

Default: *discharge*

**plant_column_power**=*string*  
Column name with the potential power \[kW\]

Default: *pot_power*

**output_struct**=*name* **\[required\]**  
Name of output vector with potential plants and their structure

Name for output vector map

**input_struct**=*name*  
Name of input vector with potential plants and their structure

Or data source for direct OGR access

**output_plant**=*name* **\[required\]**  
Name of output vector map with segments of potential plants

Name for output vector map

**output_point**=*name*  
Name of output vector map with potential intakes and restitution

Name for output vector map

**ks_derivation**=*float*  
Strickler coefficient of the derivation \[m^(1/3)/s\]

Default: *75*

**velocity_derivation**=*float*  
Flow velocity in the derivation pipe \[m/s\]

Default: *1.*

**percentage_losses**=*float*  
Percentage of losses (/gross head), if the diameter is not defined \[%\]

Default: *4*

**roughness_penstock**=*float*  
Roughness of the penstock \[mm\]

Default: *0.015*

**turbine_folder**=*string* **\[required\]**  
Path to the folder containing the text file with info about all kind of turbines

Default:

**turbine_list**=*string* **\[required\]**  
Path to the text file containing the list of the turbines considered

Default:

**n**=*float*  
Number of operative hours per year \[hours/year\]

Default: *3392*

**efficiency_shaft**=*float*  
Efficiency of the shaft (bearings friction) \[-\]

Default: *1*

**efficiency_alt**=*float*  
Efficiency of the alternator \[-\]

Default: *0.96*

**efficiency_transf**=*float*  
Efficiency of the transformer (magnetic losses) \[-\]

Default: *0.99*

**ndigits**=*integer*  
Number of digits to use for the elevation in the contour line vector map

Default: *0*

**resolution**=*float*  
Resolution use for the contour line vector map, if 0.25 approximate 703.31 tp 703.25

**contour**=*name*  
Name of the contour line vector map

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

*r.green.hydro.technical* calculates the hydropower potential considering technical constrains that include head losses, efficiencies of the turbine, the shaft, the alternator and the transformer.  
  
The input is a vector map with the intakes and restitutions of the potential plants as the one computed by r.green.hydro.recommended. The output is a vector map with the structure (derivation channel and penstock) for each potential plant with the value of the corrected power including these technical constrains.

## <span id="notes">NOTES</span>

Firstly, the module computes the **structure**. As the current potential concerns especially small hydropower (inferior to 20 MW), the structure suggested is the one for small hydropower detailed in the picture below. It is composed of an intake (A) which diverts water from the river. This water is conveyed into a derivation channel (B) with a very low slope and arrives in a forebay tank (C) which regulates the fluctuation of discharge. Finally, the penstock (D) conveys the water with the highest possible head to the turbine-alternator group (E) which produces electricity. The water is then released into the river (restitution F). We use the following vocabulary: the structure of the plant corresponds to the part with the derivation channel, the forebay tank and the penstock, whereas the segment of the plant corresponds to the part of the river (water not diverted) between the intake (A) and the restitution (F).  
  

![structure](r_green_hydro_technical_picstruct.png)  
Structure of the plants considered in the module

  
  
The power is maximized for the highest head in the penstock so the derivation channel is computed along the same quote (the low slope is neglected here) until the point which maximizes the head along the penstock. The structure is computed for both sides of the river in order to determine which one produces the most power.  
  
Using the computed structure, the module calculates the **head losses**:  
  

> \- in the derivation channel  
>
> > There are regular losses calculated thanks to Manning's formula: *Δh<sub>deriv</sub>=L\*(Q/(ks\*A\*Rh<sup>2/3</sup>))<sup>2</sup>*  
> >
> > > where Rh is the hydraulic radius (m),  
> > > A the cross sectional area of flow (m<sup>2</sup>),  
> > > L is the channel length (m),  
> > > Q is the discharge (m<sup>3</sup>/s),  
> > > ks the Strickler coefficient (m<sup>1/3</sup>/s), we consider steel as default parameter, with ks=75 m<sup>1/3</sup>/s.  
> > >   
>
> \- in the forebay tank  
>
> > There are singular losses caused by the change of section in the forebay tank and the change of direction in the penstock (steep slope).  
> > In any case, singular head losses are expressed like this: *Δh<sub>sing</sub>=K\*V<sup>2</sup>/(2g)*  
> >
> > > where V is the velocity (m/s),  
> > > g the gravity term (9,81 m/s<sup>2</sup>),  
> > > K is a coefficient determined according to the kind of singularity.
> >
> > In our case, the singular losses are the sum of the ones for these three phenomena:  
> >
> > > \- enlargement at the entrance of the forebay tank: K<sub>1</sub>=1 and V=1 m/s  
> > > - narrowing at the exit of the forebay tank: K<sub>2</sub>=0.5 and V=4Q/(πD<sup>2</sup>) m/s  
> > > - bend at the beginning of the penstock: K<sub>3</sub>=(gross head/L)<sup>2</sup>+2\*sin(ASIN(gross head/L)/2)<sup>4</sup> and V=4Q/(πD<sup>2</sup>) m/s  
> > >   
>
> \- in the penstock  
>
> > There are regular losses calculated thanks to this formula: *Δh<sub>pen</sub>=(f\*8\*L\*Q<sup>2</sup>)/(π<sup>2</sup>\*D<sup>5</sup>\*g)*  
> >
> > > where L is the penstock length (m),  
> > > D is the penstock diameter (m),  
> > > Q is the discharge (m<sup>3</sup>/s),  
> > > f is the Darcy-Weisbach friction coefficient, which can be determined by Colebrooke formula. We consider steel by default with absolute roughness of ε = 0,015 mm.  
> > >   

Then, the module chooses the **turbine** which is the most accurate for each plant. The data of possible turbines of which you have to enter the path into the turbine_folder=string field, are gathered in the folder turbine. For each turbine there is a text file with the ranges of discharge and head required to use it. There is also the efficiency in function of QW/Q_design. The turbine is designed to work at Q_design and QW corresponds to the real discharge which flows in the turbine. As we don't consider the duration curves but only the mean annual discharge, we assume that QW=Q_design.  
  
If you want to create an additional text file for another turbine model, the file has to have this scheme with the correct information at the corresponding lines:  

>     TURBINE               ALPHA_C
>     Name of the turbine    Value of alpha_c
>     Q_MIN                  Q_MAX
>     Value of q_min             Value of q_max
>     DH_MIN                 DH_MAX
>     Value of dh_min            Value of dh_max
>     QW/Q_design            ETA
>     Coordinates of the curve efficiency=f(QW/Q_design)

In the turbine folder there is already the text file called list with a large choice of turbines available. You have to enter the path of the list file into the turbine_list=string field of the GUI. But the user can also create his own text file that has to have the same structure with a list of the names of the turbines he has selected and wants to be considered.  
  
To choose the turbine, the module first selects the turbines with ranges of discharge and head containing the values of the corresponding potential plant. Among these turbines, it chooses the one which has the best efficiency for QW=Q_design.  
  
Thus the efficiency of the turbine is found. The global efficiency also includes the **efficiencies** of the shaft, the alternator and the transformer which can be chosen or they are respectively equal to 1, 0.96 and 0.99 by default.  
  
Finally, the corrected value of power which can be exploited is calculated.  
It corresponds to *P=η\*ρ\*g\*Q\*Δh<sub>net</sub>*  

> where η is the global efficiency of the plant (turbine, shaft, alternator and transformer),  
> ρ the density of water (1000 kg/m<sup>3</sup>),  
> g the gravity term (9,81 m/s<sup>2</sup>),  
> Q the discharge (m<sup>3</sup>/s),  
> Δh<sub>net</sub> the net head, that means the gross head minus head losses  
>   

The output map of the module is the one with the structure for each plant, including in the **table** the data of:  

> \- discharge (m<sup>3</sup>/s)  
> - gross head (m)  
> - kind of the channel: derivation (conduct) or penstock  
> - side of the river (option0 or option1)  
> - diameter of the channel (m)  
> - losses in the channel (m)  
>   
> Moreover, only in the penstock's line of the structure, there are:  
> - singular losses (m) in the forebay tank between the derivation channel and the penstock  
> - the total losses (m) for each structure, which are the sum of the regular losses in the derivation channel and in the penstock and the singular losses in the forebay tank  
> - net head (m), which is the gross head minus the total losses  
> - hydraulic power (hyd_power, in kW) which is the power considering the gross head and a global efficiency equal to 1. It corresponds to the theoretical power (the maximum)  
> - efficiency of the selected turbine (e_turbine)  
> - kind of the selected turbine (turbine)  
> - power (kW) which can be exploited considering the technical constrains  
> - global efficiency (power/hyd_power)  
> - max_power: yes or no, yes for the side (option1 or option0) which produces the most power

## <span id="example">EXAMPLE</span>

This example is based on the case-study of Gesso and Vermenagna valleys in the Natural Park of the Maritime Alps, Piedmont, Italy.  
  
Here is the input vector map potentialplants with the intakes and restitutions (in red) computed by r.green.hydro.recommended. The vector map with the segments of river is also visible in blue in this picture. These potential plants have a maximum length of 800 m and a distance of 800 m between them.

![input](r_green_hydro_technical_input.png)  
Potential intakes and restitutions

  
  
The following command that you can either put in the command console or the GUI of r.green.hydro.technical computes the structure of the potential plants for each side of the river and includes the corrected power on the output map table:  

<div class="code">

    r.green.hydro.technical plant=potentialplants elevation=elevation output_struct=techplants output_plant=segmentplants
    turbine_folder=/pathtothefileoftheturbine_folder  turbine_list=/pathtothefileoftheturbine_list

</div>

  
The result is shown in the following vector map called techplants. The table of this map is completed as explained in the end of the NOTES part.  
  

![output](r_green_hydro_technical_output.png)  
Structure of the potential plants in black (techplants map)

  
  

## <span id="see-also">SEE ALSO</span>

*[r.green.hydro.discharge](r.green.hydro.discharge.html)  
[r.green.hydro.delplants](r.green.hydro.delplants.html)  
[r.green.hydro.theoretical](r.green.hydro.theoretical.html)  
[r.green.hydro.recommended](r.green.hydro.recommended.html)  
[r.green.hydro.structure](r.green.hydro.structure.html)  
[r.green.hydro.optimal](r.green.hydro.optimal.html)  
[r.green.hydro.financial](r.green.hydro.financial.html)  
*

## <span id="reference">REFERENCE</span>

Picture of the plant structure taken from Micro-hydropower Systems - A Buyer's Guide, Natural Resources Canada, 2004  
Sources for the theory : Courses of French engineering schools ENSE3 Grenoble-INP (Hydraulique des ecoulements en charge) and ENGEES Strasbourg (Hydraulique a surface libre)

## <span id="authors">AUTHORS</span>

Giulia Garegnani (Eurac Research, Bolzano, Italy), Julie Gros (Eurac Research, Bolzano, Italy), manual written by Julie Gros.

## SOURCE CODE

Available at: [r.green.hydro.technical source code](https://github.com/OSGeo/grass-addons/tree/r.green/r.green.hydro/r.green.hydro.technical) ([history](https://github.com/OSGeo/grass-addons/commits/r.green/r.green.hydro/r.green.hydro.technical))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
