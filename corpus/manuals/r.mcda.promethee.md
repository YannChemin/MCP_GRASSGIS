<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mcda.promethee*** - Multicirtieria decision analysis based on PROMETHEE method

## KEYWORDS

[raster](raster.html), [MCDA](topic_MCDA.html)

## SYNOPSIS

<div id="name">

**r.mcda.promethee**  

</div>

**r.mcda.promethee --help**  

<div id="synopsis">

**r.mcda.promethee** **criteria**=*string*\[,*string*,...\] **weight**=*float*\[,*float*,...\] **positiveflow**=*string* **negativeflow**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**criteria**=*string\[,*string*,...\]* **\[required\]**  
Input geographics criteria in information system

**weight**=*float\[,*float*,...\]* **\[required\]**  
Criteria weight(s) (w1,w2,..,wn)

**positiveflow**=*string* **\[required\]**  
positive flow output map

Default: *positiveflow*

**negativeflow**=*string* **\[required\]**  
negative flow output map

Default: *negativeflow*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#cite-as" class="toc">CITE AS</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mcda.promethee* is the implementation of the a multicriteria decision analysis based on PROMETHEE algorithm (J.P. Brans and P. Vincke (1985). "A preference ranking organisation method:The PROMETHEE method for MCDM". Management Science) in GRASS GIS environment. It is one of the available tools in the r.mcda suite. It requires as an input the list of raster representing the criteria to be assessed in the multicriteria evaluation and the vector of weights to be assigned. Every single cell of the GRASS region is considered as one of the possible alternatives to evaluate and it is described with the value assumed for the same cell by the raster used as criteria. There are three output files. One represents the spatial distribution of the concordance index, the other one of the discordance index. The optimal solution is the one presenting the maximum concordance value and the minimum discordance value at the same time.

## <span id="notes">NOTES</span>

The module does not standardize the raster-criteria. Therefore, they must be prepared before by using, for example, r.mapcalc. The weights vector is always normalized so that the sum of the weights is 1.

## <span id="cite-as">CITE AS</span>

Massei, G., Rocchi, L., Paolotti, L., Greco, S., & Boggia, Decision Support Systems for environmental management: A case study on wastewater from agriculture, Journal of Environmental Management, Volume 146, 15 December 2014, Pages 491-504, ISSN 0301-4797

## <span id="reference">REFERENCE</span>

J.P. Brans and P. Vincke (1985). "A preference ranking organisation method:The PROMETHEE method for MCDM". Management Science.

GRASS Development Team (2015)

## <span id="see-also">SEE ALSO</span>

*r.mcda.ahp, r.mcda.electre, r.mcda.roughet, r.mapcalc*

## <span id="authors">AUTHORS</span>

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

## SOURCE CODE

Available at: [r.mcda.promethee source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mcda.promethee) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mcda.promethee))

Latest change: Wednesday Jun 17 14:49:28 2026 in commit: fea334c4c856ed717c54791c537c7e3634ae2ecb

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
