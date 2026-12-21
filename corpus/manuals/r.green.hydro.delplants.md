<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.green.hydro.delplants*** - Delete segments where there is an existing plant

## KEYWORDS

## SYNOPSIS

<div id="name">

**r.green.hydro.delplants**  

</div>

**r.green.hydro.delplants --help**  

<div id="synopsis">

**r.green.hydro.delplants** \[-**d**\] **hydro**=*name* \[**hydro_layer**=*string*\] **river**=*name* **output_streams**=*string* \[**output_plants**=*string*\] \[**hydro_kind_intake**=*string*\] \[**hydro_kind_turbine**=*string*\] **elevation**=*name* \[**other**=*name*\] \[**other_layer**=*name*\] \[**other_kind_intake**=*string*\] \[**other_kind_turbine**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**hydro**=*name* **\[required\]**  
Name of the vector map with the points (intake and restitution) of hydropower plants

Or data source for direct OGR access

**hydro_layer**=*string*  
Name of the vector map layer of the hydropower plants, with the following attributes: kind_label (intake/restitution), discharge \[m3/s\], id_point, id_plant

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**river**=*name* **\[required\]**  
Name of the vector map with the streams

Or data source for direct OGR access

**output_streams**=*string* **\[required\]**  
Name of the vector map with the stream segments without plants

**output_plants**=*string*  
Name of the vector map with the stream segments of the existing plants

**hydro_kind_intake**=*string*  
Value contained in the column kind_label that indicates the plant is an intake

Default: *intake*

**hydro_kind_turbine**=*string*  
Value contained in the column kind_label that indicates the plant is a restitution

Default: *restitution*

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**other**=*name*  
Name of the vector map with points (intake and restitution) of other plants such as irrigation, acqueducts, etc.

Or data source for direct OGR access

**other_layer**=*name*  
Name of the vector map layer of other plants, with the following attributes: kind_label (intake/restitution), discharge \[m3/s\], id_point, id_plant

Or data source for direct OGR access

Default: *1*

**other_kind_intake**=*string*  
Value contained in the column kind_label that indicates the plant is an intake

Default: *intake*

**other_kind_turbine**=*string*  
Value contained in the column kind_label that indicates the plant is a restitution

Default: *restitution*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.green.hydro.delplants* deletes segments of river where there is an existing plant.

## <span id="notes">NOTES</span>

This command is used to select the segments of river which are not already exploited by a plant or another structure.  
The required inputs are the elevation raster map, the map with the streams and the one with the intakes and restitution of the existing plants. In option, it is possible to add the map with the intakes and restitution of the other structures such aqueducts or irrigation in order to delete these segments too.  
It is necessary to verify in "Optional" that the intakes and restitution are well reported in the table of the input maps (hydro and other).

## <span id="example">EXAMPLE</span>

This example is based on the case-study of Mis valley in Belluno province, Veneto, Italy.  
  

![input](r_green_hydro_delplants_input.png)  
Input vector maps : streams of Mis Valley in black and intakes and restitution of existing plants in red

  
  
We use the following code to compute the available streams and obtain the next map :

<div class="code">

    r.green.hydro.delplants hydro=existingplants river=streams output=availablestreams elevation=elevation

    d.vect map=existingplants color=red

</div>

  

![output](r_green_hydro_delplants_output.png)  
Output vector map in black : streams of Mis Valley without the existing plants (intakes and restitution of existing plants are added there in red)

  

## <span id="see-also">SEE ALSO</span>

*[r.green.hydro.discharge](r.green.hydro.discharge.html)  
[r.green.hydro.financial](r.green.hydro.financial.html)  
[r.green.hydro.theoretical](r.green.hydro.theoretical.html)  
[r.green.hydro.optimal](r.green.hydro.optimal.html)  
[r.green.hydro.recommended](r.green.hydro.recommended.html)  
[r.green.hydro.structure](r.green.hydro.structure.html)  
[r.green.hydro.technical](r.green.hydro.technical.html)  
*

## <span id="authors">AUTHORS</span>

Giulia Garegnani and Pietro Zambelli (Eurac Research, Bolzano, Italy), Manual written by Julie Gros.

## SOURCE CODE

Available at: [r.green.hydro.delplants source code](https://github.com/OSGeo/grass-addons/tree/r.green/r.green.hydro/r.green.hydro.delplants) ([history](https://github.com/OSGeo/grass-addons/commits/r.green/r.green.hydro/r.green.hydro.delplants))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
