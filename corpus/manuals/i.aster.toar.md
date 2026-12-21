<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.aster.toar*** - Calculates Top of Atmosphere Radiance/Reflectance/Brightness Temperature from ASTER DN.

## KEYWORDS

[imagery](imagery.html), [radiometric conversion](topic_radiometric_conversion.html), [radiance](keywords.html#radiance), [reflectance](keywords.html#reflectance), [brightness temperature](keywords.html#brightness%20temperature), [satellite](keywords.html#satellite), [ASTER](keywords.html#ASTER)

## SYNOPSIS

<div id="name">

**i.aster.toar**  

</div>

**i.aster.toar --help**  

<div id="synopsis">

**i.aster.toar** \[-**rabcde**\] **input**=*name*\[,*name*,...\] **dayofyear**=*float* **sun_elevation**=*float* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Output is radiance (W/m2)

**-a**  
VNIR is High Gain

**-b**  
SWIR is High Gain

**-c**  
VNIR is Low Gain 1

**-d**  
SWIR is Low Gain 1

**-e**  
SWIR is Low Gain 2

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Names of ASTER DN layers (15 layers)

**dayofyear**=*float* **\[required\]**  
Day of Year of satellite overpass \[0-366\]

**sun_elevation**=*float* **\[required\]**  
Sun elevation angle (degrees, \< 90.0)

**output**=*name* **\[required\]**  
Base name of the output layers (will add .x)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.aster.toar* calculates the Top Of Atmosphere (TOA) reflectance for Terra-ASTER L1B in the visible, NIR and SWIR bands (9+1 bands) and brightness temperature for the TIR bands (5 bands), all from L1B DN values. It is useful to apply after import of original ASTER imagery that is generally in standard DN values range.

The order of input bands is

- VNIR: 1,2,3N,3B
- SWIR: 4,5,6,7,8,9
- TIR: 10,11,12,13,14

in one comma-separated list.

## <span id="notes">NOTES</span>

Internally, a gain code is defined to modify gains according to spectral bands following the GeoSystems GmbH ATCOR Ver. 2.0 Calibration Files. The function is defined in gain_aster.c file.

<div class="code">

    /*Gain Code*/
        /*0 - High (Not Applicable for band 10-14: TIR)*/
        /*1 - Normal*/
        /*2 - Low 1(Not Applicable for band 10-14: TIR)*/
        /*3 - Low 2(Not Applicable for Band 1-3N/B and 10-14)*/

</div>

## <span id="see-also">SEE ALSO</span>

*[i.landsat.toar](i.landsat.toar.html), [r.in.aster](r.in.aster.html)*

ASTER sensor data download: [ASTER: Advanced Spaceborne Thermal Emission and Reflection Radiometer](https://asterweb.jpl.nasa.gov/)

## <span id="author">AUTHOR</span>

Yann Chemin, CSU, Australia

## SOURCE CODE

Available at: [i.aster.toar source code](https://github.com/OSGeo/grass/tree/main/imagery/i.aster.toar) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.aster.toar))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
