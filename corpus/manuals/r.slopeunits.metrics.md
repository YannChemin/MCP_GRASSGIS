<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.slopeunits.metrics*** - Create metrics for slope units

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [slopeunits](keywords.html#slopeunits)

## SYNOPSIS

<div id="name">

**r.slopeunits.metrics**  

</div>

**r.slopeunits.metrics --help**  

<div id="synopsis">

**r.slopeunits.metrics** **basin**=*name* **demmap**=*name* **slumapclean**=*name* **cleansize**=*float* **areamin**=*float* **cvmin**=*float* **resolution**=*float* \[**outfile**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**basin**=*name* **\[required\]**  
Name of input vector map

Input basin

**demmap**=*name* **\[required\]**  
Input digital elevation model

**slumapclean**=*name* **\[required\]**  
Output Slope Units layer, cleaned (the main output)

**cleansize**=*float* **\[required\]**  
Slope Units size to be removed

Default: *25000*

**areamin**=*float* **\[required\]**  
Minimum area (m^2) below which the slope unit is not further segmented

**cvmin**=*float* **\[required\]**  
Minimum value of the circular variance (0.0-1.0) below which the slope unit is not further segmented

**resolution**=*float* **\[required\]**  
Resolution

**outfile**=*name*  
Output file with metrics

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

*r.slopeunits.metrics* creates metrics for slope units. Returns output "areamin, cvmin, v_fin and i_fin" to stdout, optionally writes to a file.

## <span id="example">EXAMPLE</span>

<div class="code">

    r.slopeunits.metrics \
        basin=basin_chk \
        demmap=dem_italia_isolegrandi@su_test \
        slumapclean=su_tmp_cl \
        cleansize=25000 \
        areamin=50000.0 \
        cvmin=0.05 \
        resolution=625 \
        outfile=objf_1.dat

</div>

## <span id="references">REFERENCES</span>

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## <span id="see-also">SEE ALSO</span>

*[r.slopeunits.create](r.slopeunits.create.html), [r.slopeunits.clean](r.slopeunits.clean.html), [r.slopeunits.optimize](r.slopeunits.optimize.html)*

## <span id="authors">AUTHORS</span>

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Carmen Tawalika (translation to python), [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.slopeunits.metrics source code](https://github.com/OSGeo/grass-addons/tree/raster/r.slopeunits/r.slopeunits.metrics) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.slopeunits/r.slopeunits.metrics))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
