<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.slopeunits.clean*** - Clean results of r.slopeunits.create

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [slopeunits](keywords.html#slopeunits)

## SYNOPSIS

<div id="name">

**r.slopeunits.clean**  

</div>

**r.slopeunits.clean --help**  

<div id="synopsis">

**r.slopeunits.clean** \[-**mn**\] **demmap**=*name* \[**plainsmap**=*name*\] **slumap**=*name* \[**slumapclean**=*name*\] **cleansize**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Perform quick cleaning of small-sized areas and stripes

**-n**  
Perform detailed cleaning of small-sized areas (slow)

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
Input Slope Units layer (the main input)

**slumapclean**=*name*  
Output Slope Units layer, cleaned (the main output)

**cleansize**=*float* **\[required\]**  
Slope Units size to be removed

Default: *25000*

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

*r.slopeunits.clean* cleans slope units layer, e.g. results of *r.slopeunits.create*.

## <span id="example">EXAMPLE</span>

<div class="code">

    r.slopeunits.clean \
        demmap=dem_italia_isolegrandi@su_test \
        plainsmap=flat \
        slumap=su_tmp \
        slumapclean=su_tmp_cl \
        cleansize=25000 \
        -m

</div>

## <span id="references">REFERENCES</span>

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## <span id="see-also">SEE ALSO</span>

*[r.slopeunits.create](r.slopeunits.create.html), [r.slopeunits.metrics](r.slopeunits.metrics.html), [r.slopeunits.optimize](r.slopeunits.optimize.html)*

## <span id="authors">AUTHORS</span>

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (refactoring, translation of "clean_method_3" to python), Carmen Tawalika (creation of extra addon), [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.slopeunits.clean source code](https://github.com/OSGeo/grass-addons/tree/raster/r.slopeunits/r.slopeunits.clean) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.slopeunits/r.slopeunits.clean))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
