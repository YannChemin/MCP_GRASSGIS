<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.vi*** - Calculates different types of vegetation indices.  
Uses red and nir bands mostly, and some indices require additional bands.

## KEYWORDS

[imagery](imagery.html), [vegetation index](topic_vegetation_index.html), [biophysical parameters](keywords.html#biophysical%20parameters), [NDVI](keywords.html#NDVI)

## SYNOPSIS

<div id="name">

**i.vi**  

</div>

**i.vi --help**  

<div id="synopsis">

**i.vi** **output**=*name* **viname**=*type* \[**red**=*name*\] \[**nir**=*name*\] \[**green**=*name*\] \[**blue**=*name*\] \[**band5**=*name*\] \[**band7**=*name*\] \[**soil_line_slope**=*float*\] \[**soil_line_intercept**=*float*\] \[**soil_noise_reduction**=*float*\] \[**storage_bit**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

**viname**=*type* **\[required\]**  
Type of vegetation index

Options: *arvi, ci, dvi, evi, evi2, gvi, gari, gemi, ipvi, msavi, msavi2, ndvi, ndwi, pvi, savi, sr, vari, wdvi*

Default: *ndvi*

**arvi**: Atmospherically Resistant Vegetation Index

**ci**: Crust Index

**dvi**: Difference Vegetation Index

**evi**: Enhanced Vegetation Index

**evi2**: Enhanced Vegetation Index 2

**gvi**: Green Vegetation Index

**gari**: Green Atmospherically Resistant Vegetation Index

**gemi**: Global Environmental Monitoring Index

**ipvi**: Infrared Percentage Vegetation Index

**msavi**: Modified Soil Adjusted Vegetation Index

**msavi2**: second Modified Soil Adjusted Vegetation Index

**ndvi**: Normalized Difference Vegetation Index

**ndwi**: Normalized Difference Water Index

**pvi**: Perpendicular Vegetation Index

**savi**: Soil Adjusted Vegetation Index

**sr**: Simple Ratio

**vari**: Visible Atmospherically Resistant Index

**wdvi**: Weighted Difference Vegetation Index

**red**=*name*  
Name of input red channel surface reflectance map

Range: \[0.0;1.0\]

**nir**=*name*  
Name of input nir channel surface reflectance map

Range: \[0.0;1.0\]

**green**=*name*  
Name of input green channel surface reflectance map

Range: \[0.0;1.0\]

**blue**=*name*  
Name of input blue channel surface reflectance map

Range: \[0.0;1.0\]

**band5**=*name*  
Name of input 5th channel surface reflectance map

Range: \[0.0;1.0\]

**band7**=*name*  
Name of input 7th channel surface reflectance map

Range: \[0.0;1.0\]

**soil_line_slope**=*float*  
Value of the slope of the soil line (MSAVI and PVI only)

**soil_line_intercept**=*float*  
Value of the intercept of the soil line (MSAVI only)

**soil_noise_reduction**=*float*  
Value of the factor of reduction of soil noise (MSAVI only)

**storage_bit**=*integer*  
Maximum bits for digital numbers

If data is in Digital Numbers (i.e. integer type), give the max bits (i.e. 8 for Landsat -\> \[0-255\])

Options: *7, 8, 10, 16*

Default: *8*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#background-for-users-new-to-remote-sensing" class="toc">Background for users new to remote sensing</a>
  - <a href="#vegetation-indices" class="toc">Vegetation Indices</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#calculation-of-dvi" class="toc">Calculation of DVI</a>
  - <a href="#calculation-of-evi" class="toc">Calculation of EVI</a>
  - <a href="#calculation-of-evi2" class="toc">Calculation of EVI2</a>
  - <a href="#calculation-of-gari" class="toc">Calculation of GARI</a>
  - <a href="#calculation-of-gemi" class="toc">Calculation of GEMI</a>
  - <a href="#calculation-of-gvi" class="toc">Calculation of GVI</a>
  - <a href="#calculation-of-ipvi" class="toc">Calculation of IPVI</a>
  - <a href="#calculation-of-msavi" class="toc">Calculation of MSAVI</a>
  - <a href="#calculation-of-ndvi" class="toc">Calculation of NDVI</a>
  - <a href="#calculation-of-ndwi" class="toc">Calculation of NDWI</a>
  - <a href="#calculation-of-pvi" class="toc">Calculation of PVI</a>
  - <a href="#calculation-of-savi" class="toc">Calculation of SAVI</a>
  - <a href="#calculation-of-sr" class="toc">Calculation of SR</a>
  - <a href="#calculation-of-vari" class="toc">Calculation of VARI</a>
  - <a href="#landsat-tm7-example" class="toc">Landsat TM7 example</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.vi* calculates vegetation indices based on biophysical parameters.

- ARVI: Atmospherically Resistant Vegetation Index
- CI: Crust Index
- DVI: Difference Vegetation Index
- EVI: Enhanced Vegetation Index
- EVI2: Enhanced Vegetation Index 2
- GARI: Green atmospherically resistant vegetation index
- GEMI: Global Environmental Monitoring Index
- GVI: Green Vegetation Index
- IPVI: Infrared Percentage Vegetation Index
- MSAVI2: second Modified Soil Adjusted Vegetation Index
- MSAVI: Modified Soil Adjusted Vegetation Index
- NDVI: Normalized Difference Vegetation Index
- NDWI: Normalized Difference Water Index
- PVI: Perpendicular Vegetation Index
- RVI: ratio vegetation index
- SAVI: Soil Adjusted Vegetation Index
- SR: Simple Vegetation ratio
- WDVI: Weighted Difference Vegetation Index

### <span id="background-for-users-new-to-remote-sensing">Background for users new to remote sensing</span>

Vegetation Indices are often considered the entry point of remote sensing for Earth land monitoring. They are suffering from their success, in terms that often people tend to harvest satellite images from online sources and use them directly in this module.

From Digital number to Radiance:  
Satellite imagery is commonly stored in Digital Number (DN) for storage purposes; e.g., Landsat5 data is stored in 8bit values (ranging from 0 to 255), other satellites maybe stored in 10 or 16 bits. If the data is provided in DN, this implies that this imagery is "uncorrected". What this means is that the image is what the satellite sees at its position and altitude in space (stored in DN). This is not the signal at ground yet. We call this data at-satellite or at-sensor. Encoded in the 8bits (or more) is the amount of energy sensed by the sensor inside the satellite platform. This energy is called radiance-at-sensor. Generally, satellites image providers encode the radiance-at-sensor into 8bit (or more) through an affine transform equation (y=ax+b). In case of using Landsat imagery, look at the *i.landsat.toar* for an easy way to transform DN to radiance-at-sensor. If using Aster data, try the *i.aster.toar* module.

From Radiance to Reflectance:  
Finally, once having obtained the radiance at sensor values, still the atmosphere is between sensor and Earth's surface. This fact needs to be corrected to account for the atmospheric interaction with the sun energy that the vegetation reflects back into space. This can be done in two ways for Landsat. The simple way is through *i.landsat.toar*, use e.g. the DOS correction. The more accurate way is by using *i.atcorr* (which works for many satellite sensors). Once the atmospheric correction has been applied to the satellite data, data vales are called surface reflectance. Surface reflectance is ranging from 0.0 to 1.0 theoretically (and absolutely). This level of data correction is the proper level of correction to use with *i.vi*.

### <span id="vegetation-indices">Vegetation Indices</span>

**ARVI: Atmospheric Resistant Vegetation Index**

ARVI is resistant to atmospheric effects (in comparison to the NDVI) and is accomplished by a self correcting process for the atmospheric effect in the red channel, using the difference in the radiance between the blue and the red channels (Kaufman and Tanre 1996).

<div class="code">

    arvi( redchan, nirchan, bluechan )

    ARVI = (nirchan - (2.0*redchan - bluechan)) /
           ( nirchan + (2.0*redchan - bluechan))

</div>

**CI: Crust Index**

Advantage is taken of a unique spectral feature of soil biogenic crust containing cyanobacteria. It has been shown that the special phycobilin pigment in cyanobacteria contributes in producing a relatively higher reflectance in the blue spectral region than the same type of substrate without the biogenic crust. The spectral crust index (CI) is based on the normalized difference between the RED and the BLUE spectral values (Karnieli, 1997, DOI: 10.1080/014311697218368).

<div class="code">

    ci ( bluechan, redchan )

    CI = 1 - (redchan - bluechan) /
           (redchan + bluechan)

</div>

**DVI: Difference Vegetation Index**

<div class="code">

    dvi( redchan, nirchan )

    DVI = ( nirchan - redchan )

</div>

**EVI: Enhanced Vegetation Index**

The enhanced vegetation index (EVI) is an optimized index designed to enhance the vegetation signal with improved sensitivity in high biomass regions and improved vegetation monitoring through a de-coupling of the canopy background signal and a reduction in atmosphere influences (Huete A.R., Liu H.Q., Batchily K., van Leeuwen W. (1997). A comparison of vegetation indices global set of TM images for EOS-MODIS. Remote Sensing of Environment, 59:440-451).

<div class="code">

    evi( bluechan, redchan, nirchan )

    EVI = 2.5 * ( nirchan - redchan ) /
          ( nirchan + 6.0 * redchan - 7.5 * bluechan + 1.0 )

</div>

**EVI2: Enhanced Vegetation Index 2**

A 2-band EVI (EVI2), without a blue band, which has the best similarity with the 3-band EVI, particularly when atmospheric effects are insignificant and data quality is good (Zhangyan Jiang ; Alfredo R. Huete ; Youngwook Kim and Kamel Didan 2-band enhanced vegetation index without a blue band and its application to AVHRR data. Proc. SPIE 6679, Remote Sensing and Modeling of Ecosystems for Sustainability IV, 667905 (october 09, 2007) [doi:10.1117/12.734933](https://doi.org/10.1117/12.734933)).

<div class="code">

    evi2( redchan, nirchan )

    EVI2 = 2.5 * ( nirchan - redchan ) /
           ( nirchan + 2.4 * redchan + 1.0 )

</div>

**GARI: green atmospherically resistant vegetation index**

The formula was actually defined: Gitelson, Anatoly A.; Kaufman, Yoram J.; Merzlyak, Mark N. (1996) Use of a green channel in remote sensing of global vegetation from EOS- MODIS, Remote Sensing of Environment 58 (3), 289-298. [doi:10.1016/s0034-4257(96)00072-7](https://doi.org/10.1016/s0034-4257(96)00072-7)

<div class="code">

    gari( redchan, nirchan, bluechan, greenchan )

    GARI = ( nirchan - (greenchan - (bluechan - redchan))) /
           ( nirchan + (greenchan - (bluechan - redchan)))

</div>

**GEMI: Global Environmental Monitoring Index**

<div class="code">

    gemi( redchan, nirchan )

    GEMI = (( (2*((nirchan * nirchan)-(redchan * redchan)) +
           1.5*nirchan+0.5*redchan) / (nirchan + redchan + 0.5)) *
           (1 - 0.25 * (2*((nirchan * nirchan)-(redchan * redchan)) +
           1.5*nirchan+0.5*redchan) / (nirchan + redchan + 0.5))) -
           ( (redchan - 0.125) / (1 - redchan))

</div>

**GVI: Green Vegetation Index**

<div class="code">

    gvi( bluechan, greenchan, redchan, nirchan, chan5chan, chan7chan)

    GVI = ( -0.2848 * bluechan - 0.2435 * greenchan -
          0.5436 * redchan + 0.7243 * nirchan + 0.0840 * chan5chan-
          0.1800 * chan7chan)

</div>

**IPVI: Infrared Percentage Vegetation Index**

<div class="code">

    ipvi( redchan, nirchan )

    IPVI = nirchan/(nirchan+redchan)

</div>

**MSAVI2: second Modified Soil Adjusted Vegetation Index**

<div class="code">

    msavi2( redchan, nirchan )

    MSAVI2 = (1/2)*(2*NIR+1-sqrt((2*NIR+1)^2-8*(NIR-red)))

</div>

**MSAVI: Modified Soil Adjusted Vegetation Index**

<div class="code">

    msavi( redchan, nirchan )

    MSAVI = s(NIR-s*red-a) / (a*NIR+red-a*s+X*(1+s*s))

</div>

where a is the soil line intercept, s is the soil line slope, and X is an adjustment factor which is set to minimize soil noise (0.08 in original papers).

**NDVI: Normalized Difference Vegetation Index**

<div class="code">

    ndvi( redchan, nirchan )


    Satellite specific band numbers ([NIR, Red]):
      MSS Bands        = [ 7,  5]
      TM1-5,7 Bands    = [ 4,  3]
      TM8 Bands        = [ 5,  4]
      Sentinel-2 Bands = [ 8,  4]
      AVHRR Bands      = [ 2,  1]
      SPOT XS Bands    = [ 3,  2]
      AVIRIS Bands     = [51, 29]

    NDVI = (NIR - Red) / (NIR + Red)

</div>

**NDWI: Normalized Difference Water Index** (after McFeeters, 1996)

This index is suitable to detect water bodies.

<div class="code">

    ndwi( greenchan, nirchan )

    NDWI = (green - NIR) / (green + NIR)

</div>

The water content of leaves can be estimated with another NDWI (after Gao, 1996):

<div class="code">

    ndwi( greenchan, nirchan )

    NDWI = (NIR - SWIR) / (NIR + SWIR)

</div>

This index is important for monitoring vegetation health (not implemented).

**PVI: Perpendicular Vegetation Index**

<div class="code">

    pvi( redchan, nirchan, soil_line_slope )

    PVI = sin(a)NIR-cos(a)red

</div>

**SAVI: Soil Adjusted Vegetation Index**

<div class="code">

    savi( redchan, nirchan )

    SAVI = ((1.0+0.5)*(nirchan - redchan)) / (nirchan + redchan +0.5)

</div>

**SR: Simple Vegetation ratio**

<div class="code">

    sr( redchan, nirchan )

    SR = (nirchan/redchan)

</div>

**VARI: Visible Atmospherically Resistant Index** VARI was designed to introduce an atmospheric self-correction (Gitelson A.A., Kaufman Y.J., Stark R., Rundquist D., 2002. Novel algorithms for estimation of vegetation fraction Remote Sensing of Environment (80), pp76-87.)

<div class="code">

    vari = ( bluechan, greenchan, redchan )

    VARI = (green - red ) / (green + red - blue)

</div>

**WDVI: Weighted Difference Vegetation Index**

<div class="code">

    wdvi( redchan, nirchan, soil_line_weight )

    WDVI = nirchan - a * redchan
    if(soil_weight_line == None):
       a = 1.0   #slope of soil line

</div>

## <span id="examples">EXAMPLES</span>

### <span id="calculation-of-dvi">Calculation of DVI</span>

The calculation of DVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.1 -p
    i.vi blue=band.1 red=band.3 nir=band.4 viname=dvi output=dvi
    r.univar -e dvi

</div>

### <span id="calculation-of-evi">Calculation of EVI</span>

The calculation of EVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.1 -p
    i.vi blue=band.1 red=band.3 nir=band.4 viname=evi output=evi
    r.univar -e evi

</div>

### <span id="calculation-of-evi2">Calculation of EVI2</span>

The calculation of EVI2 from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=evi2 output=evi2
    r.univar -e evi2

</div>

### <span id="calculation-of-gari">Calculation of GARI</span>

The calculation of GARI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.1 -p
    i.vi blue=band.1 green=band.2 red=band.3 nir=band.4 viname=gari output=gari
    r.univar -e gari

</div>

### <span id="calculation-of-gemi">Calculation of GEMI</span>

The calculation of GEMI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=gemi output=gemi
    r.univar -e gemi

</div>

### <span id="calculation-of-gvi">Calculation of GVI</span>

The calculation of GVI (Green Vegetation Index - Tasseled Cap) from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    # assuming Landsat-7
    i.vi blue=band.1 green=band.2 red=band.3 nir=band.4 band5=band.5 band7=band.7 viname=gvi output=gvi
    r.univar -e gvi

</div>

### <span id="calculation-of-ipvi">Calculation of IPVI</span>

The calculation of IPVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=ipvi output=ipvi
    r.univar -e ipvi

</div>

### <span id="calculation-of-msavi">Calculation of MSAVI</span>

The calculation of MSAVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=msavi output=msavi
    r.univar -e msavi

</div>

### <span id="calculation-of-ndvi">Calculation of NDVI</span>

The calculation of NDVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=ndvi output=ndvi
    r.univar -e ndvi

</div>

### <span id="calculation-of-ndwi">Calculation of NDWI</span>

The calculation of NDWI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.2 -p
    i.vi green=band.2 nir=band.4 viname=ndwi output=ndwi
    r.colors ndwi color=byg -n
    r.univar -e ndwi

</div>

### <span id="calculation-of-pvi">Calculation of PVI</span>

The calculation of PVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 soil_line_slope=0.45 viname=pvi output=pvi
    r.univar -e pvi

</div>

### <span id="calculation-of-savi">Calculation of SAVI</span>

The calculation of SAVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=savi output=savi
    r.univar -e savi

</div>

### <span id="calculation-of-sr">Calculation of SR</span>

The calculation of SR from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi red=band.3 nir=band.4 viname=sr output=sr
    r.univar -e sr

</div>

### <span id="calculation-of-vari">Calculation of VARI</span>

The calculation of VARI from the reflectance values is done as follows:

<div class="code">

    g.region raster=band.3 -p
    i.vi blue=band.2 green=band.3 red=band.4 viname=vari output=vari
    r.univar -e vari

</div>

### <span id="landsat-tm7-example">Landsat TM7 example</span>

The following examples are based on a LANDSAT TM7 scene included in the North Carolina sample dataset.

#### Preparation: DN to reflectance

As a first step, the original DN (digital number) pixel values must be converted to reflectance using *i.landsat.toar*. To do so, we make a copy (or rename the channels) to match *i.landsat.toar*'s input scheme:

<div class="code">

    g.copy raster=lsat7_2002_10,lsat7_2002.1
    g.copy raster=lsat7_2002_20,lsat7_2002.2
    g.copy raster=lsat7_2002_30,lsat7_2002.3
    g.copy raster=lsat7_2002_40,lsat7_2002.4
    g.copy raster=lsat7_2002_50,lsat7_2002.5
    g.copy raster=lsat7_2002_61,lsat7_2002.61
    g.copy raster=lsat7_2002_62,lsat7_2002.62
    g.copy raster=lsat7_2002_70,lsat7_2002.7
    g.copy raster=lsat7_2002_80,lsat7_2002.8

</div>

Calculation of reflectance values from DN using DOS1 (metadata obtained from [p016r035_7x20020524.met.gz](https://grassbook.org/wp-content/uploads/ncexternal/landsat/2002/p016r035_7x20020524.met.gz)):

<div class="code">

    i.landsat.toar input=lsat7_2002. output=lsat7_2002_toar. sensor=tm7 \
      method=dos1 date=2002-05-24 sun_elevation=64.7730999 \
      product_date=2004-02-12 gain=HHHLHLHHL

</div>

The resulting Landsat channels are names `lsat7_2002_toar.1 .. lsat7_2002_toar.8`.

#### Calculation of NDVI

The calculation of NDVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=lsat7_2002_toar.3 -p
    i.vi red=lsat7_2002_toar.3 nir=lsat7_2002_toar.4 viname=ndvi \
         output=lsat7_2002.ndvi
    r.colors lsat7_2002.ndvi color=ndvi

    d.mon wx0
    d.rast.leg lsat7_2002.ndvi

</div>

![North Carolina dataset: NDVI](i_vi_ndvi.png)  
North Carolina dataset: NDVI

#### Calculation of ARVI

The calculation of ARVI from the reflectance values is done as follows:

<div class="code">

    g.region raster=lsat7_2002_toar.3 -p
    i.vi blue=lsat7_2002_toar.1 red=lsat7_2002_toar.3 nir=lsat7_2002_toar.4 \
         viname=arvi output=lsat7_2002.arvi

    d.mon wx0
    d.rast.leg lsat7_2002.arvi

</div>

![North Carolina dataset: ARVI](i_vi_arvi.png)  
North Carolina dataset: ARVI

#### Calculation of GARI

The calculation of GARI from the reflectance values is done as follows:

<div class="code">

    g.region raster=lsat7_2002_toar.3 -p
    i.vi blue=lsat7_2002_toar.1 green=lsat7_2002_toar.2 red=lsat7_2002_toar.3 \
         nir=lsat7_2002_toar.4 viname=gari output=lsat7_2002.gari

    d.mon wx0
    d.rast.leg lsat7_2002.gari

</div>

![North Carolina dataset: GARI](i_vi_gari.png)  
North Carolina dataset: GARI

## <span id="notes">NOTES</span>

Originally from kepler.gps.caltech.edu ([FAQ](https://web.archive.org/web/20150922165402/http://www.yale.edu/ceo/Documentation/rsvegfaq.html)):

A FAQ on Vegetation in Remote Sensing  
Written by Terrill W. Ray, Div. of Geological and Planetary Sciences, California Institute of Technology, email: terrill@mars1.gps.caltech.edu

Snail Mail: Terrill Ray  
Division of Geological and Planetary Sciences  
Caltech, Mail Code 170-25  
Pasadena, CA 91125

## <span id="references">REFERENCES</span>

AVHRR, Landsat TM5:

- Bastiaanssen, W.G.M., 1995. Regionalization of surface flux densities and moisture indicators in composite terrain; a remote sensing approach under clear skies in mediterranean climates. PhD thesis, Wageningen Agricultural Univ., The Netherland, 271 pp. ([PDF](https://edepot.wur.nl/206553))
- [Index DataBase: List of available Indices](https://www.indexdatabase.de/db/i.php)

## <span id="see-also">SEE ALSO</span>

*[i.albedo](i.albedo.html), [i.aster.toar](i.aster.toar.html), [i.landsat.toar](i.landsat.toar.html), [i.atcorr](i.atcorr.html), [i.tasscap](i.tasscap.html)*

## <span id="authors">AUTHORS</span>

Baburao Kamble, Asian Institute of Technology, Thailand  
Yann Chemin, Asian Institute of Technology, Thailand

## SOURCE CODE

Available at: [i.vi source code](https://github.com/OSGeo/grass/tree/main/imagery/i.vi) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.vi))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
