<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.lmf*** - Performs Temporal Local Maximum Fitting of vegetation indices, works also for surface reflectance data.

## KEYWORDS

[imagery](imagery.html), [LMF](topic_LMF.html), [Vegetation Indices](keywords.html#Vegetation%20Indices), [Atmospheric correction](keywords.html#Atmospheric%20correction), [Temporal](keywords.html#Temporal)

## SYNOPSIS

<div id="name">

**i.lmf**  

</div>

**i.lmf --help**  

<div id="synopsis">

**i.lmf** **input**=*name*\[,*name*,...\] **ndate**=*integer* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Names of input layers

**ndate**=*integer* **\[required\]**  
Number of map layers per year

**output**=*name* **\[required\]**  
Name of the output layer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.lmf* calculates the Local maximum fitting of a temporal image series, intially for vegetation indices, it also works for surface reflectance.

This is a first level port, only a fast fitting is done, see TODO.

The number of bands is potentially several years, **nfiles** and **ndates** are respectively the number of pixels and the number of pixels in a year.

## <span id="notes">NOTES</span>

Original links are found here SAWADA, 2001: [http://www.affrc.go.jp/ANDES/sawady/index.html](https://web.archive.org/web/20110523233556/http://www.affrc.go.jp/ANDES/sawady/index.html) NAGATANI et al., 2002: [http://www.gisdevelopment.net/aars/acrs/2002/pos2/184.pdf](https://web.archive.org/web/20051222023531/http://www.gisdevelopment.net/aars/acrs/2002/pos2/184.pdf) Yann Chemin and Kiyoshi Honda repaired it and ported it from SGI/OpenMP to Linux. [http://www.rsgis.ait.ac.th/~honda/lmf/lmf.html](https://web.archive.org/web/20070824132301/http://www.rsgis.ait.ac.th/~honda/lmf/lmf.html)

## <span id="todo">TODO</span>

Port the full detailed algorithm from Fortran, and vastly unemcomber/clean it. It will make the algorithm must slower though, gaining only a marginal fitting strength, for my actual experience with VIs curves.

## <span id="see-also">SEE ALSO</span>

*[r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, The Philippines

## SOURCE CODE

Available at: [i.lmf source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.lmf) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.lmf))

Latest change: Monday Aug 03 18:07:04 2026 in commit: 1fffc78a3a64044018bbff49f55c41b396c1299b

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
