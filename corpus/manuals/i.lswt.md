<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.lswt*** - Computes Lake Surface Water Temperatures (inland water bodies) from TOA Brightness Temperatures.

## KEYWORDS

[imagery](imagery.html), [LSWT](topic_LSWT.html), [MODIS](keywords.html#MODIS), [AVHRR](keywords.html#AVHRR), [AATSR](keywords.html#AATSR), [SEVIRI](keywords.html#SEVIRI), [IMG](keywords.html#IMG)

## SYNOPSIS

<div id="name">

**i.lswt**  

</div>

**i.lswt --help**  

<div id="synopsis">

**i.lswt** \[-**i**\] **ainput**=*name* **binput**=*name* **basename**=*basename* **satellite**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Display split-window coefficients and exit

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

**ainput**=*name* **\[required\]**  
Brightness Temperature (10.5 - 11.5 micro m)

**binput**=*name* **\[required\]**  
Brightness Temperature (11.5 - 12.5 micro m)

**basename**=*basename* **\[required\]**  
Name for output basename raster map(s)

**satellite**=*string* **\[required\]**  
Satellite name

Options: *NOAA07-AVHRR, NOAA09-AVHRR, NOAA11-AVHRR, NOAA12-AVHRR, NOAA14-AVHRR, NOAA15-AVHRR, NOAA16-AVHRR, NOAA17-AVHRR, NOAA18-AVHRR, NOAA19-AVHRR, METOPA-AVHRR, ERS1-ATSR1, ERS2-ATSR2, Envisat-AATSR, Terra-MODIS, Aqua-MODIS, GOES8-IMG, GOES9-IMG, GOES10-IMG, GOES11-IMG, GOES12-IMG, GOES13-IMG, MSG1-SEVIRI, MSG2-SEVIRI*

**NOAA07-AVHRR**: Use split-window coefficients for NOAA07-AVHRR

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.lswt* computes Lake Water Surface Temperature (LSWT) from moderate resolution polar orbiting satellites with dual thermal channels. Given the Top Of Atmosphere(TOA) Brightness Temperatures (BT) derived from the thermal channels of the supported satellites, the module computes surface temperature. For water surface (lakes/inland water bodies), the module uses a simplified non-linear split-window algorithm.

## <span id="notes">NOTES</span>

The non-linear split window equation used here is:

<div class="code">

    LSWT = Ti + c1 * (Ti - Tj) + c2 * (Ti - Tj) ^ 2 + c0

</div>

Where Ti and Tj are Brightness temperatures derived from dual thermal channels 10.5 - 11.5 micro m and 11.5 - 12.5 micro m respectively. The split window equation and the coefficients c0,c1,c2 are taken from Jimenez-Munoz et.al (2008).

## <span id="example">EXAMPLE</span>

<div class="code">

    r.mask vect=watermask cats=1 --o
    i.lswt in1=NSS.LHRR.NP.D14177.S1312_b4 in2=NSS.LHRR.NP.D14177.S1312_b5 \
      basename=NSS.LHRR.NP.D14177.S1312 satellite=NOAA19-AVHRR

</div>

## <span id="references">REFERENCES</span>

The satellite specific split-window coefficients are taken from:

- Jimenez-Munoz, J.-C., Sobrino, J.A., 2008. Split-Window Coefficients for Land Surface Temperature Retrieval From Low-Resolution Thermal Infrared Sensors. IEEE Geoscience and Remote Sensing Letters 5, 806-809. ([DOI](https://doi.org/10.1109/LGRS.2008.2001636))

A new method to develop continuos time series of LSWT from historical AVHRR is explained below, uses the same split window technique implemented here:

- Pareeth, S., Delucchi, L., Metz, M., Rocchini, D., Devasthale, A., Raspaud, M., Adrian, R., Salmaso, N., Neteler, M., 2016. New Automated Method to Develop Geometrically Corrected Time Series of Brightness Temperatures from Historical AVHRR LAC Data. Remote Sensing 8, 169. ([DOI](https://doi.org/10.3390/rs8030169))

## <span id="see-also">SEE ALSO</span>

*[i.landsat8.swlst](i.landsat8.swlst.html), [i.emissivity](https://grass.osgeo.org/grass-stable/manuals/i.emissivity.html)*

## <span id="author">AUTHOR</span>

Sajid Pareeth; Fondazione Edmund Mach, Italy

## SOURCE CODE

Available at: [i.lswt source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.lswt) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.lswt))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
