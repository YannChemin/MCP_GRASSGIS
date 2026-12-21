<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.rh*** - Water in atmosphere: relative humidity, water vapour (saturated, actual)

## KEYWORDS

[imagery](imagery.html), [atmosphere](topic_atmosphere.html), [humidity](keywords.html#humidity), [water vapour](keywords.html#water%20vapour), [precipitable water](keywords.html#precipitable%20water)

## SYNOPSIS

<div id="name">

**i.rh**  

</div>

**i.rh --help**  

<div id="synopsis">

**i.rh** \[-**sae**\] **pw**=*name* **pa**=*name* **ta**=*name* **dem**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Output the saturated water vapour (esat)

**-a**  
Output the actual water vapour (eact)

**-e**  
Output the atmospheric emissivity (eatm)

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

**pw**=*name* **\[required\]**  
Name of the Precipitable Water layer

**pa**=*name* **\[required\]**  
Name of the Atmospheric Pressure layer

**ta**=*name* **\[required\]**  
Name of the mean daily air temperature layer

**dem**=*name* **\[required\]**  
Name of the elevation layer

**output**=*name* **\[required\]**  
Name of the output layer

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

*i.rh* calculates the relative humidity -s will return saturated water vapour instead. -a will return actual water vapour instead.

## <span id="notes">NOTES</span>

## <span id="references">REFERENCES</span>

https://www.researchgate.net/publication/227247013_High-resolution_Surface_Relative_Humidity_Computation_Using_MODIS_Image_in_Peninsular_Malaysia/

## <span id="see-also">SEE ALSO</span>

*[i.vi](https://grass.osgeo.org/grass-stable/manuals/i.vi.html), [i.albedo](https://grass.osgeo.org/grass-stable/manuals/i.albedo.html), [i.wi](i.wi.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, Plumergat, France

## SOURCE CODE

Available at: [i.rh source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.rh) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.rh))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
