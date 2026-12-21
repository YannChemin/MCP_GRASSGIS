<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.topo.corr*** - Computes topographic correction of reflectance.

## KEYWORDS

[imagery](imagery.html), [terrain](topic_terrain.html), [topographic correction](keywords.html#topographic%20correction)

## SYNOPSIS

<div id="name">

**i.topo.corr**  

</div>

**i.topo.corr --help**  

<div id="synopsis">

**i.topo.corr** \[-**is**\] \[**input**=*name*\[,*name*,...\]\] **output**=*name* **basemap**=*name* **zenith**=*float* \[**azimuth**=*float*\] \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Output sun illumination terrain model

**-s**  
Scale output to input and copy color rules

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

**input**=*name\[,*name*,...\]*  
Name of reflectance raster maps to be corrected topographically

**output**=*name* **\[required\]**  
Name (flag -i) or prefix for output raster maps

**basemap**=*name* **\[required\]**  
Name of input base raster map (elevation or illumination)

**zenith**=*float* **\[required\]**  
Solar zenith in degrees

**azimuth**=*float*  
Solar azimuth in degrees (only if flag -i)

**method**=*string*  
Topographic correction method

Options: *cosine, minnaert, c-factor, percent*

Default: *c-factor*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#method:-cosine" class="toc">Method: cosine</a>
  - <a href="#method:-minnaert" class="toc">Method: minnaert</a>
  - <a href="#method:-c-factor" class="toc">Method: c-factor</a>
  - <a href="#method:-percent" class="toc">Method: percent</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.topo.corr* is used to topographically correct reflectance from imagery files, e.g. obtained with *i.landsat.toar*, using a sun illumination terrain model. This illumination model represents the cosine of the incident angle *i*, i.e. the angle between the normal to the ground and the sun rays.

Note: If needed, the sun position can be calculated for a given date and time with *r.sunmask*.

![Figure showing terrain and solar angles](i_topo_corr_angles.png)  
Figure showing terrain and solar angles

Using the **-i** flag and given an elevation basemap (metric), *i.topo.corr* creates a simple illumination model using the formula:

- cos_i = cos(s) \* cos(z) + sin(s) \* sin(z) \* cos(a - o)

where,

- *i* is the incident angle to be calculated,
- *s* is the terrain slope angle (from *r.slope.aspect*),
- *z* is the solar zenith angle (i.e., 90° - solar horizon angle from *r.sunmask*),
- *a* the solar azimuth angle (from *r.sunmask*),
- *o* the terrain aspect angle (from *r.slope.aspect*).

For each band file, the corrected reflectance (ref_c) is calculate from the original reflectance (ref_o) using one of the four offered methods (one lambertian and two non-lambertian).

### <span id="method:-cosine">Method: cosine</span>

- ref_c = ref_o \* cos_z / cos_i

### <span id="method:-minnaert">Method: minnaert</span>

- ref_c = ref_o \* (cos_z / cos_i) ^k

where, *k* is obtained by linear regression of  
ln(ref_o) = ln(ref_c) - k ln(cos_i/cos_z)

### <span id="method:-c-factor">Method: c-factor</span>

- ref_c = ref_o \* (cos_z + c)/ (cos_i + c)

where, *c* is a/m from ref_o = a + m \* cos_i

### <span id="method:-percent">Method: percent</span>

We can use cos_i to estimate the percent of solar incidence on the surface, then the transformation (cos_i + 1)/2 varied from 0 (surface in the side in opposition to the sun: infinite correction) to 1 (direct exhibition to the sun: no correction) and the corrected reflectance can be calculated as

- ref_c = ref_o \* 2 / (cos_i + 1)

## <span id="notes">NOTES</span>

1.  The illumination model (cos_i) with flag -i uses the actual region as limits and the resolution of the elevation map.
2.  The topographic correction use the full reflectance file (null remain null) and its resolution.
3.  The elevation map to calculate the illumination model should be metric.

## <span id="examples">EXAMPLES</span>

First, make a illumination model from the elevation map (here, SRTM). Then make perform the topographic correction of e.g. the bands toar.5, toar.4 and toar.3 with output as tcor.toar.5, tcor.toar.4, and tcor.toar.3 using c-factor (= c-correction) method:

<div class="code">

    # first pass: create illumination model
    i.topo.corr -i base=SRTM zenith=33.3631 azimuth=59.8897 output=SRTM.illumination

    # second pass: apply illumination model
    i.topo.corr base=SRTM.illumination input=toar.5,toar.4,toar.3 output=tcor \
      zenith=33.3631 method=c-factor

</div>

## <span id="references">REFERENCES</span>

- Law K.H. and Nichol J, 2004. Topographic Correction For Differential Illumination Effects On Ikonos Satellite Imagery. International Archives of Photogrammetry Remote Sensing and Spatial Information, pp. 641-646.
- Meyer, P. and Itten, K.I. and Kellenberger, KJ and Sandmeier, S. and Sandmeier, R., 1993. Radiometric corrections of topographically induced effects on Landsat TM data in alpine terrain. Photogrammetric Engineering and Remote Sensing 48(17).
- Riaño, D. and Chuvieco, E. and Salas, J. and Aguado, I., 2003. Assessment of Different Topographic Corrections in Landsat-TM Data for Mapping Vegetation Types. IEEE Transactions On Geoscience And Remote Sensing, Vol. 41, No. 5
- Twele A. and Erasmi S, 2005. Evaluating topographic correction algorithms for improved land cover discrimination in mountainous areas of Central Sulawesi. Göttinger Geographische Abhandlungen, vol. 113.

## <span id="see-also">SEE ALSO</span>

*[i.landsat.toar](i.landsat.toar.html), [r.mapcalc](r.mapcalc.html), [r.sun](r.sun.html) [r.sunmask](r.sunmask.html)*

## <span id="author">AUTHOR</span>

E. Jorge Tizado (ej.tizado unileon es)  
Dept. Biodiversity and Environmental Management, University of León, Spain

Figure derived from Neteler & Mitasova, 2008.

## SOURCE CODE

Available at: [i.topo.corr source code](https://github.com/OSGeo/grass/tree/main/imagery/i.topo.corr) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.topo.corr))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
