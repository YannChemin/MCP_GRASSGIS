<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.water*** - Water detection from satellite data derived indices, 1 if found, 0 if not

## KEYWORDS

[imagery](imagery.html), [water](topic_water.html), [detection](keywords.html#detection)

## SYNOPSIS

<div id="name">

**i.water**  

</div>

**i.water --help**  

<div id="synopsis">

**i.water** **ndvi**=*name* \[**albedo**=*name*\] \[**modref7**=*name*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**ndvi**=*name* **\[required\]**  
Name of the NDVI layer \[-\]

**albedo**=*name*  
Name of the Albedo layer \[-\]

**modref7**=*name*  
Name of the Modis surface reflectance band 7 layer \[-\]

**output**=*name* **\[required\]**  
Name of the output water layer \[0/1\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.water* calculates a water layer after Xiao et al (2005) and Roy et al (2005). If input is albedo and ndvi, it will process in generic mode. If input is ndvi and MODIS Band 7 reflectance, it will process in MODIS mode.

## <span id="notes">NOTES</span>

## <span id="references">REFERENCES</span>

Xiao X., Boles S., Liu J., Zhuang D., Frokling S., Li C., Salas W., Moore III B. (2005). Mapping paddy rice agriculture in southern China using multi-temporal MODIS images. Remote Sensing of Environment 95:480-492. Roy D.P., Jin Y., Lewis P.E., Justice C.O. (2005). Prototyping a global algorithm for systematic fire-affected area mapping using MODIS time series data. Remote Sensing of Environment 97:137-162.

## <span id="see-also">SEE ALSO</span>

*[i.vi](https://grass.osgeo.org/grass-stable/manuals/i.vi.html), [i.albedo](https://grass.osgeo.org/grass-stable/manuals/i.albedo.html) [i.wi](i.wi.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Insitute, The Philippines

## SOURCE CODE

Available at: [i.water source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.water) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.water))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
