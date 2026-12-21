<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.atcorr2*** - Atmospheric correction using grass_sixsv (6SV2.1 LUT-based).

## KEYWORDS

[imagery](imagery.html), [atmospheric correction](topic_atmospheric_correction.html), [radiometric conversion](keywords.html#radiometric%20conversion), [reflectance](keywords.html#reflectance), [satellite](keywords.html#satellite), [6SV](keywords.html#6SV)

## SYNOPSIS

<div id="name">

**i.atcorr2**  

</div>

**i.atcorr2 --help**  

<div id="synopsis">

**i.atcorr2** \[-**iPR**\] **input**=*name* **output**=*name* \[**wavelength**=*float*\] \[**sza**=*float*\] \[**vza**=*float*\] \[**raa**=*float*\] \[**altitude**=*float*\] \[**target_elevation**=*float*\] \[**doy**=*integer*\] \[**atmosphere**=*string*\] \[**aerosol**=*string*\] \[**aod**=*string*\] \[**h2o**=*string*\] \[**aod_val**=*float*\] \[**h2o_val**=*float*\] \[**ozone**=*float*\] \[**surface_pressure**=*float*\] \[**elevation**=*name*\] \[**aod_map**=*name*\] \[**h2o_map**=*name*\] \[**parameters**=*name*\] \[**lut**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Output reflectance multiplied by 10000 as integer

**-P**  
Enable vector (Stokes) polarization in LUT computation

**-R**  
Load all bands into RAM before processing (faster for small scenes; ensure sufficient free memory)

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

**input**=*name* **\[required\]**  
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**wavelength**=*float*  
Centre wavelength of the input band (µm)

Required unless parameters= (6S file) provides it

**sza**=*float*  
Solar zenith angle (degrees)

Required unless parameters= (6S file) is given

**vza**=*float*  
View zenith angle (degrees)

Default: *5.0*

**raa**=*float*  
Relative azimuth angle (degrees)

Default: *90.0*

**altitude**=*float*  
Sensor altitude (km)

Use \>900 for satellite orbit (default 1000); 0 = ground level

Default: *1000.0*

**target_elevation**=*float*  
Mean target elevation above sea level (km)

Sets the surface pressure; overridden by elevation= and surface_pressure=

Default: *0.0*

**doy**=*integer*  
Day of year \[1-365\]

Required for radiance→TOA reflectance conversion

**atmosphere**=*string*  
Atmospheric model

Default: the model in parameters=, else us62

Options: *none, tropical, midsum, midwin, subarctsum, suarctwint, us62*

**aerosol**=*string*  
Aerosol model

Default: the model in parameters=, else continental

Options: *none, continental, maritime, urban, desert*

**aod**=*string*  
AOD at 550 nm LUT grid values (comma-separated)

Default: *0.0,0.1,0.2,0.5*

**h2o**=*string*  
Column water vapour LUT grid values, g/cm² (comma-separated)

Default: *1.0,2.0,3.5*

**aod_val**=*float*  
AOD value for correction, used without aod_map=

Single AOD at 550 nm; if omitted, mid-LUT value is used

**h2o_val**=*float*  
H₂O column value for correction, g/cm², used without h2o_map=

**ozone**=*float*  
Ozone column (Dobson units; 0 = use standard atmosphere)

Default: *300.0*

**surface_pressure**=*float*  
Surface pressure (hPa; 0 = use standard atmosphere)

Default: *0.0*

**elevation**=*name*  
Input elevation raster map (m above sea level)

Its mean over the input map is used; overrides target_elevation=

**aod_map**=*name*  
Per-pixel AOD raster map

Spatially variable AOD at 550 nm; overrides aod_val=

**h2o_map**=*name*  
Per-pixel H₂O column raster map (g/cm²)

Spatially variable water vapour column; overrides h2o_val=

**parameters**=*name*  
6S parameter file (i.atcorr format)

Extracts SZA and geometry; explicit options override file values

**lut**=*name*  
Binary LUT file

If the file exists it is loaded; otherwise computed and saved

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#processing" class="toc">Processing</a>
  - <a href="#options" class="toc">Options</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.atcorr2* corrects one raster band for the atmosphere with the 6SV2.1 radiative transfer engine of the [libsixsv](https://github.com/YannChemin/libsixsv) library. It converts at-sensor radiance to surface reflectance.

The engine fills a look-up table (LUT) over aerosol optical depth (AOD) and column water vapour at the wavelength of the band. The correction interpolates this table. The module is written in C and uses OpenMP.

The input is calibrated radiance in W m⁻² sr⁻¹ µm⁻¹. The options **wavelength**, **doy** and **sza** are needed (**sza** can come from **parameters**).

### <span id="processing">Processing</span>

1.  The LUT is computed, or read from **lut** when that file exists.

2.  Radiance becomes top-of-atmosphere reflectance, limited to the range 0 to 2:

    ``` text
    rho_toa = (pi * L * d2) / (E0 * cos(sza))
    ```

    *d2* is the squared Earth-Sun distance from **doy** and *E0* the solar irradiance at **wavelength**.

3.  The atmospheric terms are taken from the LUT, for the whole scene or for each pixel with **aod_map** or **h2o_map**.

4.  Surface reflectance is:

    ``` text
    y = (rho_toa - R_atm) / (T_down * T_up)
    rho_boa = y / (1 + s_alb * y)
    ```

### <span id="options">Options</span>

- **wavelength**: centre wavelength of the band in µm. It is always required.
- **sza**, **vza**, **raa**: solar zenith, view zenith (default 5) and relative azimuth (default 90) angles in degrees.
- **doy**: day of year, always required.
- **altitude**: sensor altitude in km (default 1000, a satellite; 0 is ground level).
- **atmosphere**: none, tropical, midsum, midwin, subarctsum, suarctwint or us62. The default is the model of **parameters**, else us62.
- **aerosol**: none, continental, maritime, urban or desert. The default is the model of **parameters**, else continental.
- **aod**, **h2o**: LUT grid values, separated by commas (AOD at 550 nm; water vapour in g/cm²). Up to 64 each.
- **aod_val**, **h2o_val**: the values used for the correction. Without **aod_val** the AOD of **parameters** is used, or the middle grid value; without **h2o_val**, the middle grid value.
- **aod_map**, **h2o_map**: rasters with a value per pixel. The other quantity keeps its scene value when only one map is given.
- **ozone**: in Dobson units (default 300; 0 uses the standard atmosphere).
- **surface_pressure**: in hPa (default 0: from the elevation, else the standard atmosphere).
- **elevation**: ground elevation map in metres, of which the mean is used.
- **target_elevation**: mean ground elevation in km.
- **parameters**: 6S conditions file in the format of *i.atcorr*. The solar zenith angle is approximated from its date, time and latitude, and its visibility or AOD line gives the AOD (3.912 / visibility in km). Its atmosphere and aerosol codes are used when **atmosphere** and **aerosol** are not given.
- **lut**: binary LUT file, read when it exists and written otherwise.

Flags: **-P** computes the LUT with polarization, **-R** loads the whole scene into memory, and **-i** writes the reflectance times 10000 as integers.

## <span id="notes">NOTES</span>

The module links the system library *libsixsv* (Debian packages *libsixsv1* and *libsixsv-dev*, built from the [libsixsv](https://github.com/YannChemin/libsixsv) repository).

A LUT file can be reused for the same band, and one written by *i.hyper.atcorr* for a set of wavelengths can be used for each of them. The module stops when **wavelength** differs from the nearest one in the file by more than 0.005 µm. An existing file is read and never overwritten. The file does not hold the geometry or the atmosphere: use it only with the settings it was made with.

The computational region is not used: the output has the region of the input map.

The elevation sets the surface pressure with the standard atmosphere (ISA): the mean of **elevation**, else **target_elevation**. It does not change the result for each pixel, and **surface_pressure** overrides it.

A pixel that is null in **aod_map** or **h2o_map** is null in the output.

The conditions file of *i.atcorr* can use atmosphere codes 0 to 6 and aerosol codes 0 to 4. Other codes stop the module unless **atmosphere** or **aerosol** is given. The engine computes *desert* as *continental* and, for the gas profile, *none* as *us62*.

## <span id="examples">EXAMPLES</span>

Correct a Sentinel-2 red band:

``` sh
i.atcorr2 input=s2_b04_rad output=s2_b04_boa wavelength=0.665 \
    sza=28.5 vza=4.0 raa=95.0 doy=180 \
    aod=0.05,0.15,0.30 h2o=1.0,2.5 aod_val=0.12 h2o_val=1.8
```

Use AOD and water vapour maps:

``` sh
i.atcorr2 input=red_rad output=red_boa wavelength=0.640 sza=30.0 doy=200 \
    aod_map=aod_550nm h2o_map=tcw \
    aod=0.0,0.1,0.2,0.4,0.8 h2o=0.5,1.5,3.0,5.0
```

Keep the LUT of a band in a file and use it again:

``` sh
i.atcorr2 input=red_a output=red_a_boa wavelength=0.665 sza=30 doy=180 lut=red.lut
i.atcorr2 input=red_b output=red_b_boa wavelength=0.665 sza=30 doy=180 lut=red.lut
```

Use a 6S conditions file:

``` sh
i.atcorr2 input=etm4_rad output=etm4_boa parameters=etm4.txt \
    wavelength=0.776 doy=150
```

## <span id="references">REFERENCES</span>

- Vermote, E.F., Tanré, D., Deuzé, J.L., Herman, M., Morcrette, J.J. (1997). Second simulation of the satellite signal in the solar spectrum, 6S: an overview. IEEE Transactions on Geoscience and Remote Sensing, 35(3), 675-686.
- Kotchenova, S.Y., Vermote, E.F., Matarrese, R., Klemm, F.J. (2006). Validation of a vector version of the 6S radiative transfer code for atmospheric correction of satellite data. Applied Optics, 45(26), 6762-6774.
- Thuillier, G., et al. (2003). The solar spectral irradiance from 200 to 2400 nm as measured by the SOLSPEC spectrometer from the Atlas and Eureca missions. Solar Physics, 214(1), 1-22.

## <span id="see-also">SEE ALSO</span>

*[i.atcorr](https://grass.osgeo.org/grass-stable/manuals/i.atcorr.html), [i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.atcorr2 source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.atcorr2) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.atcorr2))

Latest change: Wednesday Dec 02 20:56:40 2026 in commit: 61b0644b2dabf70fc765a293135c2b63e042e15e

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
