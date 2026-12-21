<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.albedo*** - Computes broad band albedo from surface reflectance.

## KEYWORDS

[imagery](imagery.html), [albedo](topic_albedo.html), [reflectance](keywords.html#reflectance), [satellite](keywords.html#satellite), [Landsat](keywords.html#Landsat), [Sentinel](keywords.html#Sentinel), [ASTER](keywords.html#ASTER), [AVHRR](keywords.html#AVHRR), [MODIS](keywords.html#MODIS)

## SYNOPSIS

<div id="name">

**i.albedo**  

</div>

**i.albedo --help**  

<div id="synopsis">

**i.albedo** \[-**mnl8sacd**\] **input**=*name*\[,*name*,...\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
MODIS (7 input bands:1,2,3,4,5,6,7)

**-n**  
NOAA AVHRR (2 input bands:1,2)

**-l**  
Landsat 5+7 (6 input bands:1,2,3,4,5,7)

**-8**  
Landsat 8 (7 input bands:1,2,3,4,5,6,7)

**-s**  
Sentinel-2 (6 input bands: B2,B3,B4,B8,B11,B12 surface reflectance in \[0,1\]; Bonafoni & Sekertekin 2020 coefficients)

**-a**  
ASTER (6 input bands:1,3,5,6,8,9)

**-c**  
Aggressive mode (Landsat)

Albedo dry run to calculate some water to beach/sand/desert stretching, a kind of simple atmospheric correction

**-d**  
Soft mode (MODIS)

Albedo dry run to calculate some water to beach/sand/desert stretching, a kind of simple atmospheric correction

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.albedo* calculates the albedo, that is the Shortwave surface reflectance in the range of 0.3-3 micro-meters. It takes as input individual bands of surface reflectance originating from MODIS, AVHRR, Landsat or Aster satellite sensors and calculates the albedo for those. This is a precursor to *r.sun* and any energy-balance processing.

## <span id="notes">NOTES</span>

It uses for Landsat 8 the weighted average reflectance (temporary solution until an algorithm is found).

It assumes MODIS product surface reflectance in \[0;10000\].

## <span id="example">EXAMPLE</span>

The following example creates the raster map "albedo_lsat7_1987" from the LANDSAT-TM5 bands in the North Carolina dataset:

<div class="code">

    g.region raster=lsat5_1987_10 -p
    i.albedo -l input=lsat5_1987_10,lsat5_1987_20,lsat5_1987_30,lsat5_1987_40,lsat5_1987_50,lsat5_1987_70 output=albedo_lsat7_1987

</div>

![i.albedo LANDSAT-TM5 1987 example](i_albedo_landsat5.png)  
*Figure: Resulting albedo map from LANDSAT 5*

The following example creates the raster map "albedo_lsat7_2000" from the LANDSAT-TM7 bands in the North Carolina dataset:

<div class="code">

    g.region raster=lsat7_2000_10 -p
    i.albedo -l input=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30,lsat7_2000_40,lsat7_2000_50,lsat7_2000_70 output=albedo_lsat7_2000

</div>

![i.albedo LANDSAT-TM7 2000 example](i_albedo_landsat7.png)  
*Figure: Resulting albedo map from LANDSAT 7*

## <span id="todo">TODO</span>

Maybe change input requirement of MODIS to \[0.0-1.0\]?

## <span id="references">REFERENCES</span>

For a 2 band determination of the Aster BB Albedo see the following:

Salleh and Chan, 2014. Land Surface Albedo Determination: Remote Sensing and Statistical Validation. in proceedings of FIG 2014 ([PDF](https://www.fig.net/resources/proceedings/fig_proceedings/fig2014/papers/ts05g/TS05G_salleh_chan_6910.pdf))

## <span id="see-also">SEE ALSO</span>

*[r.sun](r.sun.html), [i.vi](i.vi.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [i.albedo source code](https://github.com/OSGeo/grass/tree/main/imagery/i.albedo) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.albedo))

Latest change: Wednesday Sep 23 17:28:56 2026 in commit: 3ca4643388f26a98e9dc92d08146d82637bc2242

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
