<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mcda.input*** - Generates a raster map classified with Dominance Rough Set Approach. Use \*.rls file from JAMM, 4eMka2 etc.

## KEYWORDS

[raster](raster.html), [Dominance Rough Set Approach](topic_Dominance_Rough_Set_Approach.html), [Multi Criteria Decision Analysis (MCDA)](keywords.html#Multi%20Criteria%20Decision%20Analysis%20(MCDA))

## SYNOPSIS

<div id="name">

**r.mcda.input**  

</div>

**r.mcda.input --help**  

<div id="synopsis">

**r.mcda.input** \[-**kjl**\] **input**=*string* **output**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
file \*.rls from software 4eMka2

**-j**  
file \*.rls from software jMAF (NOT YET IMPLEMENTED)

**-l**  
do not remove single rules in vector format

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

**input**=*string* **\[required\]**  
File name with rules (\*.rls)

**output**=*string* **\[required\]**  
output classified raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.mcda.input* module will read a \*rls file output from jMAF, JAMM or 4eMka2 sofware [Laboratory of Intelligent Decision Support Systems - Poznan University.](http://idss.cs.put.poznan.pl/) and returns maps of the rules

*(GRASS python Script)*

## <span id="notes">NOTES</span>

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[r.roughset](r.roughset.html), [r.mcda.regime](r.mcda.regime.html), [r.mcda.fuzzy](r.mcda.fuzzy.html) [r.mcda.electre](r.mcda.electre.html), [r.mcda.ahp](r.mcda.ahp.html) [r.mcda.roughset](r.mcda.roughset.html) [r.mcda.input](r.mcda.input.html) [r.mcda.output](r.mcda.output.html)*

## <span id="authors">AUTHORS</span>

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

## SOURCE CODE

Available at: [r.mcda.input source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mcda.input) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mcda.input))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
