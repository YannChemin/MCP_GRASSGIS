<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.spec.sam*** - Performs Spectral angle mapping on satellite/aerial images

## KEYWORDS

[imagery](imagery.html), [spectral angle mapping](topic_spectral_angle_mapping.html), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**i.spec.sam**  

</div>

**i.spec.sam --help**  

<div id="synopsis">

**i.spec.sam** **group**=*name* **input**=*name* **result**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**group**=*name* **\[required\]**  
Name of input imagery group

**input**=*name* **\[required\]**  
Matrix file containing spectral signatures

**result**=*string* **\[required\]**  
Raster map prefix to hold spectral angles

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.spec.sam* is used to perform Spectral Angle Mapping.

*Input matrix of signatures* \# Channels: r g b i1 i2 i3 \# Enter spectra linewise! \# 1. Sagebrush \# 2. Saltbush \# 3. Soil \# 4. Dry grass \# Matrix: 4 by 6 row0: 8.87 13.14 11.71 35.85 28.26 10.54 row1: 13.59 20.12 19.61 70.66 34.82 16.35 row2: 28.26 34.82 38.27 40.1 38.27 23.7 row3: 10.54 16.35 23.7 38.98 40.1 38.98

## <span id="examples">EXAMPLES</span>

<div class="code">

    TODO

</div>

## <span id="references">REFERENCES</span>

- Neteler, M., 1999: Spectral Mixture Analysis von Satellitendaten zur Bestimmung von Bodenbedeckungsgraden im Hinblick auf die Erosionsmodellierung. M.Sc. thesis, University of Hannover, Germany.
- Neteler, M., D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C. Furlanello, 2004. New image processing tools for GRASS. - In Proc. Free/Libre and Open Source Software for Geoinformatics: GIS-GRASS Users Conference, 12-14 Sep 2004, Bangkok, Thailand.
- Neteler, M., D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C. Furlanello, 2005. An integrated toolbox for image registration, fusion and classification. International Journal of Geoinformatics, 1(1), pp. 51-61. ([PDF](https://www.grassbook.org/wp-content/uploads/neteler/papers/neteler2005_IJG_051-061_draft.pdf))

## <span id="see-also">SEE ALSO</span>

[i.spec.unmix](i.spec.unmix.html),

## <span id="authors">AUTHORS</span>

Markus Neteler, University of Hannover, 1999  
Updated to GRASS GIS 7: Yann Chemin, 2015

## SOURCE CODE

Available at: [i.spec.sam source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.spec.sam) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.spec.sam))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
