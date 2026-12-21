<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mcda.roughset*** - Generates a MCDA map from several criteria maps using Dominance Rough Set Approach.

## KEYWORDS

[raster](raster.html), [Dominance Rough Set Approach](topic_Dominance_Rough_Set_Approach.html), [Multi Criteria Decision Analysis (MCDA)](keywords.html#Multi%20Criteria%20Decision%20Analysis%20(MCDA))

## SYNOPSIS

<div id="name">

**r.mcda.roughset**  

</div>

**r.mcda.roughset --help**  

<div id="synopsis">

**r.mcda.roughset** \[-**ln**\] **criteria**=*name*\[,*name*,...\] **preferences**=*character* **decision**=*name* **outputMap**=*string* **outputTxt**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
do not remove single rules in vector format

**-n**  
compute null value as zero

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
gain,cost

**decision**=*name* **\[required\]**  
Name of decision raster map

**outputMap**=*string* **\[required\]**  
Output classified raster map

**outputTxt**=*name* **\[required\]**  
Name for output files (base for \*.isf and \*.rls files)

Default: *infosys*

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

*r.mcda.roughset* is the python implementation of the dominance rough set approach (Domlem algorithm) in GRASS GIS environment. It requires the following input:  
1. the geographical criteria constituting the information system for the rough set analysis; they have to describe environmental, economic or social issues(**criteria**=*name\[,name,...\]*);  
2. the preference (**preferences**=*character*)for each criteria used in analysis (gain or cost with comma separator)  
3. the theme in which areas with the issues to be studied are classified (with crescent preference values) (**decision**=*string*).

An information system is generated and Domlem algorithm is applied for extraction a minimal set of rules.

The algorithm builds two text files (**outputTxt**=*name*): the first with isf extension for more deep analysis with non geographic software like 4emka and JAMM ; the second file with rls extension hold all the set of rules generate. An output map (**outputMap**=*string*)is generated for region classification with the rules finded and the criteria stored in GRASS geodb.

## <span id="notes">NOTES</span>

The module can work very slowly with high number of criteria and sample. For bug please contact Gianluca Massei (g_mass@libero.it)

## <span id="reference">REFERENCE</span>

1.  Greco S., Matarazzo B., Slowinski R.: *Rough sets theory for multicriteria decision analysis*. European Journal of Operational Research, 129, 1 (2001) 1-47.

2.  Greco S., Matarazzo B., Slowinski R.: *Multicriteria classification by dominance-based rough set approach*. In: W.Kloesgen and J.Zytkow (eds.), Handbook of Data Mining and Knowledge Discovery, Oxford University Press, New York, 2002.

3.  Greco S., Matarazzo B., Slowinski, R., Stefanowski, J.: *An Algorithm for Induction of Decision Rules Consistent with the Dominance Principle*. In W. Ziarko, Y. Yao (eds.): Rough Sets and Current Trends in Computing. Lecture Notes in Artificial Intelligence 2005 (2001) 304 - 313. Springer-Verlag

4.  Greco, S., B. Matarazzo, R. Slowinski and J. Stefanowski: *Variable consistency model of dominance-based rough set approach.* In W.Ziarko, Y.Yao (eds.): Rough Sets and Current Trends in Computing. Lecture Notes in Artificial Intelligence 2005 (2001) 170 - 181. Springer-Verlag

5.  <https://en.wikipedia.org/wiki/Dominance-based_rough_set_approach> - “Dominance-based rough set approach”

6.  <https://fcds.cs.put.poznan.pl/IDSS/software/software_and_projects.htm> - Software from Laboratory of intelligent decision support system in Poznań University of Technology

## <span id="see-also">SEE ALSO</span>

*r.mcda.fuzzy, r.mcda.electre, r.mcda.regime, r.to.drsa, r.in.drsa*

## <span id="authors">AUTHORS</span>

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

## SOURCE CODE

Available at: [r.mcda.roughset source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mcda.roughset) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mcda.roughset))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
