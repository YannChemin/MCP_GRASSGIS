<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mcda.ahp*** - Generates a raster map classified with analytic hierarchy process (AHP).

## KEYWORDS

[raster](raster.html), [Analytic Hierarchy Process (AHP)](topic_Analytic_Hierarchy_Process_(AHP).html), [Multi Criteria Decision Analysis (MCDA)](keywords.html#Multi%20Criteria%20Decision%20Analysis%20(MCDA))

## SYNOPSIS

<div id="name">

**r.mcda.ahp**  

</div>

**r.mcda.ahp --help**  

<div id="synopsis">

**r.mcda.ahp** \[-**k**\] **criteria**=*name*\[,*name*,...\] **pairwise**=*string* **output**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
build a void pairwise comparison matrix and exit (no yet implemented)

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

**pairwise**=*string* **\[required\]**  
Pairwise comparison matrix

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

The *r.mcda.ahp* Generate a raster map classified with analytic hierarchy process (AHP) \[Saaty, 1977 and Saaty & Vargas, 1991\]

*(GRASS python Script)*

## <span id="notes">NOTES</span>

It is mandatory to build a pairwise comparation table with the same order of input of criteria maps in the criteria field.

Example: r.mcda.ahp criteria=reclass_slope,reclass_sand,reclass_elev pairwise=pairwise output=outputMap

The file "pairwise" has to have a structure like this:

\#start file

1.0, 0.2, 3.0

5.0, 1.0, 5.0

0.3, 0.2, 1.0

\#comment: order: reclass_slope,reclass_sand,reclass\_

\#end file

The first row and first column are related to the first criteria (reclass_slope in our case); the second row and second column are related to the second criteria (reclass_sand in our case) and the third row and third column are related to the third criteria ( reclass_elev in our cas), and so on.

In the work directory should be generated a log.txt file were you can find additional information like: eigenvectors, eigenvalues, weights

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[r.roughset](r.roughset.html), [r.mcda.regime](r.mcda.regime.html), [r.mcda.fuzzy](r.mcda.fuzzy.html) [r.mcda.electre](r.mcda.electre.html), [r.mcda.roughset](r.mcda.roughset.html) [r.in.drsa](r.in.drsa.html) [r.to.drsa](r.to.drsa.html)*

## <span id="authors">AUTHORS</span>

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

## SOURCE CODE

Available at: [r.mcda.ahp source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mcda.ahp) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mcda.ahp))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
