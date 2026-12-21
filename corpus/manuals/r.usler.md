<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.usler*** - Computes USLE R factor, Rainfall erosivity index.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [rainfall](keywords.html#rainfall), [soil](keywords.html#soil), [erosion](keywords.html#erosion)

## SYNOPSIS

<div id="name">

**r.usler**  

</div>

**r.usler --help**  

<div id="synopsis">

**r.usler** **input**=*name* **output**=*name* **method**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of annual precipitation raster map \[mm/year\]

**output**=*name* **\[required\]**  
Name for output USLE R raster map \[MJ.mm/ha.hr.year\]

**method**=*string* **\[required\]**  
Name of USLE R equation

Options: *roose, morgan, foster, elswaify*

Default: *morgan*

**roose**: Roosle (1975)

**morgan**: Morgan (1974)

**foster**: Foster (1981)

**elswaify**: El-Swaify (1985)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.usler* calculates USLE R factor for Rainfall erosivity. It enables several empirical equations: Roosle (1975), Morgan (1974), Foster(1981) and El-Swaify (1985).

## <span id="notes">NOTES</span>

*r.watershed* provides for USLE L, S, LS factors.

## <span id="example">EXAMPLE</span>

TBD.

## <span id="see-also">SEE ALSO</span>

*[r.uslek](r.uslek.html), [r.watershed](r.watershed.html)*

## <span id="authors">AUTHORS</span>

Natialia Medvedeva, SIC-ISDC, Ashgabat, Turkmenistan  
Yann Chemin, SIC-ISDC, Ashgabat, Turkmenistan

## SOURCE CODE

Available at: [r.usler source code](https://github.com/OSGeo/grass/tree/main/raster/r.usler) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.usler))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
