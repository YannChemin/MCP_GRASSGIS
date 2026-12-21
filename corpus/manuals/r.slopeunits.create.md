<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.slopeunits.create*** - Create a raster layer of slope units

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [slopeunits](keywords.html#slopeunits)

## SYNOPSIS

<div id="name">

**r.slopeunits.create**  

</div>

**r.slopeunits.create --help**  

<div id="synopsis">

**r.slopeunits.create** \[-**gs**\] **demmap**=*name* \[**plainsmap**=*name*\] **slumap**=*name* \[**slumapvect**=*name*\] \[**circvarmap**=*name*\] \[**areamap**=*name*\] **thresh**=*float* **areamin**=*float* \[**areamax**=*float*\] **cvmin**=*float* **rf**=*integer* **maxiteration**=*integer* \[**generalize_treshold**=*float*\] \[**convergence**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Generalize Slope Units vector layer

**-s**  
SFD (D8) flow in r.watershed (default is MFD)

SFD: single flow direction, MFD: multiple flow direction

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

**demmap**=*name* **\[required\]**  
Input digital elevation model

**plainsmap**=*name*  
Input raster map of alluvial plains

**slumap**=*name* **\[required\]**  
Output Slope Units layer (the main output)

**slumapvect**=*name*  
Output Slope Units layer as vector layer

**circvarmap**=*name*  
Output Circular Variance layer

**areamap**=*name*  
Output Area layer; values in square meters

**thresh**=*float* **\[required\]**  
Initial threshold (m^2).

**areamin**=*float* **\[required\]**  
Minimum area (m^2) below which the slope unit is not further segmented

**areamax**=*float*  
Maximum area (m^2) above which the slope unit is segmented irrespective of aspect

**cvmin**=*float* **\[required\]**  
Minimum value of the circular variance (0.0-1.0) below which the slope unit is not further segmented

**rf**=*integer* **\[required\]**  
Factor used to iterativelly reduce initial threshold: newthresh=thresh-thresh/reductionfactor

**maxiteration**=*integer* **\[required\]**  
maximum number of iteration to do before the procedure is in any case stopped

**generalize_treshold**=*float*  
Threshold for maximal tolerance value for v.generalize

Options: *0-1000000000*

Default: *20*

**convergence**=*integer*  
Convergence factor for MFD in r.watershed (1-10)

1 = most diverging flow, 10 = most converging flow. Recommended: 5

Default: *5*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.slopeunits.create* creates a raster layer of slope units. Optionally, a vector map can be created.

## <span id="example">EXAMPLE</span>

<div class="code">

    r.slopeunits.create \
        demmap=dem_italia_isolegrandi@su_test \
        plainsmap=flat \
        slumap=su_tmp \
        thresh=250000 \
        areamin=200000 \
        cvmin=0.25 \
        rf=2 \
        maxiteration=50

</div>

## <span id="references">REFERENCES</span>

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## <span id="see-also">SEE ALSO</span>

*[r.slopeunits.clean](r.slopeunits.clean.html), [r.slopeunits.metrics](r.slopeunits.metrics.html), [r.slopeunits.optimize](r.slopeunits.optimize.html)*

## <span id="authors">AUTHORS</span>

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (refactoring), [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.slopeunits.create source code](https://github.com/OSGeo/grass-addons/tree/raster/r.slopeunits/r.slopeunits.create) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.slopeunits/r.slopeunits.create))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
