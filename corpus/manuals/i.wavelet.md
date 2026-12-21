<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.wavelet*** - Decompostion/Recomposition in temporal dimension using wavelets

## KEYWORDS

[imagery](imagery.html), [wavelet](topic_wavelet.html), [fusion](keywords.html#fusion)

## SYNOPSIS

<div id="name">

**i.wavelet**  

</div>

**i.wavelet --help**  

<div id="synopsis">

**i.wavelet** \[-**iHD**\] \[**input_group_to_decompose**=*name*\] \[**output_lp1_from_decomposition**=*name*\] \[**output_lp2_from_decomposition**=*name*\] \[**output_hp1_from_decomposition**=*name*\] \[**output_hp2_from_decomposition**=*name*\] \[**input_lp2_group_for_recomposition**=*name*\] \[**input_hp1_group_for_recomposition**=*name*\] \[**input_hp2_group_for_recomposition**=*name*\] \[**output_from_recomposition**=*name*\] \[**wavelet_sample_rate**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Recomposition (Default: Decomposition)

**-H**  
Use Haar wavelets

**-D**  
Use Daubechies wavelets (specify resolution=4,6,8,10,12,14,16,18,20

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

**input_group_to_decompose**=*name*  
Name of input imagery group

**output_lp1_from_decomposition**=*name*  
Name for output raster map

**output_lp2_from_decomposition**=*name*  
Name for output raster map

**output_hp1_from_decomposition**=*name*  
Name for output raster map

**output_hp2_from_decomposition**=*name*  
Name for output raster map

**input_lp2_group_for_recomposition**=*name*  
Name of input imagery group

**input_hp1_group_for_recomposition**=*name*  
Name of input imagery group

**input_hp2_group_for_recomposition**=*name*  
Name of input imagery group

**output_from_recomposition**=*name*  
Name of input raster map

**wavelet_sample_rate**=*integer*  
4,6,8,10,12,14,16,18,20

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

*i.wavelet* Decomposes the time-series with the requested wavelet. The output will have 4 components, High-Pass Level 1 and 2, Low-Pass Level 1 and 2. Low Pass Level 1 can be recomposed using HP2 and LP2 using the recomposition mode.  
This module is designed to make a temporal fusion from multi-sources.

## <span id="notes">NOTES</span>

## <span id="todo">TODO</span>

More wavelet families to be included.

## <span id="see-also">SEE ALSO</span>

*[r.hants](r.hants.html), [i.lmf](i.lmf.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Water Management Institute

## SOURCE CODE

Available at: [i.wavelet source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.wavelet) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.wavelet))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
