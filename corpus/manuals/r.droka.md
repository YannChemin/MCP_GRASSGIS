<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.droka*** - Calculates run-out distance of a falling rock mass

## KEYWORDS

[rock mass](rock_mass.html), [rockfall](topic_rockfall.html)

## SYNOPSIS

<div id="name">

**r.droka**  

</div>

**r.droka --help**  

<div id="synopsis">

**r.droka** **dem**=*string* **start**=*string* **ang**=*float* **red**=*float* **m**=*float* **num**=*integer* **prefix**=*name* \[**n**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**dem**=*string* **\[required\]**  
Digital Elevation Model

**start**=*string* **\[required\]**  
Name of starting points map

**ang**=*float* **\[required\]**  
Shadow angle

**red**=*float* **\[required\]**  
Reduction value

Options: *0-1*

Default: *0.9*

**m**=*float* **\[required\]**  
Value of rock mass (kg)

**num**=*integer* **\[required\]**  
Number of boulders (\>=1)

**prefix**=*name* **\[required\]**  
Prefix for output raster maps

**n**=*integer*  
Buffer distance (meters)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#input" class="toc">INPUT</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The intersection between the topographic profile and the line starting from the point of detachment with a certain angle to the horizontal line defines the point of maximum propagation (Evans and Hungr, 1993; Jaboyedoff and Labiouse, 2003). The angle of inclination and the line of propagation are defined as zenith angle and shadow zone. This script defines rockfall zones from a digital elevation model (DEM) and vector layer containing starting point or points.

![](r_droka_img.png)

***Energy line used for the cone method from the top or the bottom of a cliff (shadow angle), according to various authors (Image from Jaboyedoff and Labiouse, 2003)***

## <span id="input">INPUT</span>

**Digital Elevation Model** = name

**Starting points** = name

**Shadow angle** = integer

**Reduction value** = double

**Number of boulders** = integer

**Rock mass** = double

**Output prefix** = string

**Buffer distance** = integer

## <span id="output">OUTPUT</span>

**r.droka generates 5 raster maps and a vector map.** The names of all output maps start with the prefix defined by the parameter prefix followed by the name of map

- *prefix*\_propagation: raster map representing the area of propagation. If are used multiple source points, each pixel shows the percentage of passage (%)
- *prefix*\_vel_max: maximum rock-fall translational velocities (m/sec)
- *prefix*\_vel_med: medium rock-fall translational velocities (m/sec)
- *prefix*\_vel_max: medium kinetic energy (kJ)
- *prefix*\_en_max: maximum kinetic energy (kJ)
- *prefix*\_starting: vector map of starting points

## <span id="references">REFERENCES</span>

FILIPELLO A., GIULIANI A., MANDRONE G. (2010) - Rock Slopes Failure Susceptibility Analysis: From Remote Sensing Measurements to Geographic Information System Raster Modules. American Journal of Environmental Sciences 6 (6): 489-494, 2010 ISSN 1553-345X 2010 Science Publications.

JABOYEDOFF M., LABIOUSE V. (2003) - Preliminary assessment of rockfall hazard based on GIS Data. Proceeding of the 10th ISRM Congress, South African Inst. Min. Met., Johannesburg, pp: 575-578

EVANS, S.G., HUNGR O. (1993). The assessment of rock fall hazard at the base of the talus slope. Can. Geotech. J., 30: 620-636. DOI: 10.1139/t93-054

## <span id="see-also">SEE ALSO</span>

## <span id="authors">AUTHORS</span>

Andrea Filipello, University of Turin, Italy

Daniele Strigaro, University of Milan, Italy

## SOURCE CODE

Available at: [r.droka source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.droka) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.droka))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
