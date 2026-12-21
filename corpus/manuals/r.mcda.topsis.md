<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mcda.topsis*** - Generates a MCDA map based on TOPSIS algorthm.

## KEYWORDS

[raster](raster.html), [Multi Criteria Decision Analysis (MCDA)](topic_Multi_Criteria_Decision_Analysis_(MCDA).html)

## SYNOPSIS

<div id="name">

**r.mcda.topsis**  

</div>

**r.mcda.topsis --help**  

<div id="synopsis">

**r.mcda.topsis** **criteria**=*name*\[,*name*,...\] **preferences**=*character* **weights**=*float*\[,*float*,...\] **topsismap**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**criteria**=*name\[,*name*,...\]* **\[required\]**  
Name of criteria raster maps

**preferences**=*character* **\[required\]**  
preference (gain,cost)

**weights**=*float\[,*float*,...\]* **\[required\]**  
weights (w1,w2,...,wn)

**topsismap**=*string* **\[required\]**  
Ranked raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mcda.topsis* implements the ideal point algorithms based on TOPSIS model and returns a raster map shown the ranking geospatial alternatives. The user has to provide the weight values and preference (gain or cost) directly

## <span id="notes">NOTES</span>

For bug please contact Gianluca Massei (g_mass@libero.it)

## <span id="reference">REFERENCE</span>

1.  Hwang C. L. and Yoon K. Multiple Objective Decision Making Methods and Applications, A State-of-the-Art Survey.Springer - Verlag , 1981.

## <span id="see-also">SEE ALSO</span>

*r.mcda.fuzzy, r.mcda.electre, r.mcda.roughset, r.to.drsa, r.in.drsa*

## <span id="authors">AUTHORS</span>

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

## SOURCE CODE

Available at: [r.mcda.topsis source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mcda.topsis) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mcda.topsis))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
