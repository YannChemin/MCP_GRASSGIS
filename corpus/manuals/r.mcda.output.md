<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mcda.output*** - Exports criteria raster maps and decision raster map in a \*.isf file (e.g. 4eMka2, jMAF) for dominance rough set approach analysis.

## KEYWORDS

[raster](raster.html), [Dominance Rough Set Approach](topic_Dominance_Rough_Set_Approach.html), [Multi Criteria Decision Analysis (MCDA)](keywords.html#Multi%20Criteria%20Decision%20Analysis%20(MCDA))

## SYNOPSIS

<div id="name">

**r.mcda.output**  

</div>

**r.mcda.output --help**  

<div id="synopsis">

**r.mcda.output** **attributes**=*name*\[,*name*,...\] **preferences**=*character* **decision**=*name* **output**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**attributes**=*name\[,*name*,...\]* **\[required\]**  
Name of criteria raster maps

**preferences**=*character* **\[required\]**  
gain,cost,none

**decision**=*name* **\[required\]**  
Name of decision raster map

**output**=*name* **\[required\]**  
Name for output file (\*.isf file, Information System)

Default: *infosys.isf*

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

The *r.mcda.output* module will export raster maps as a \*isf file readable in jMAF, JAMM or 4eMka2 sofware [Laboratory of Intelligent Decision Support Systems - Poznan University.](http://idss.cs.put.poznan.pl/)

*(GRASS python Script)*

## <span id="notes">NOTES</span>

This module, as all GRASS raster modules, will export cells based on the current region settings. See the *g.region* module for details.

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[r.roughset](r.roughset.html), [r.mcda.regime](r.mcda.regime.html) [r.mcda.fuzzy](r.mcda.fuzzy.html) [r.mcda.electre](r.mcda.electre.html) [r.mcda.roughset](r.mcda.roughset.html), [r.mcda.input](r.mcda.input.html)*

## <span id="authors">AUTHORS</span>

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

## SOURCE CODE

Available at: [r.mcda.output source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mcda.output) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mcda.output))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
