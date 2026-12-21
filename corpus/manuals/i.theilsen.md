<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.theilsen*** - Computes Theil-Sen estimator from spectrum.

## KEYWORDS

[imagery](imagery.html), [Theil-Sen](topic_Theil-Sen.html), [Estimator](keywords.html#Estimator), [Mann-Kendall](keywords.html#Mann-Kendall)

## SYNOPSIS

<div id="name">

**i.theilsen**  

</div>

**i.theilsen --help**  

<div id="synopsis">

**i.theilsen** **group**=*name* **subgroup**=*name* **output**=*name* **mannkendall**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**group**=*name* **\[required\]**  
Name of imagery group

**subgroup**=*name* **\[required\]**  
Name of imagery subgroup

**output**=*name* **\[required\]**  
Name of Theil-Sen slope map

**mannkendall**=*name* **\[required\]**  
Name of Mann-Kendall test map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.theilsen* A method for robust linear regression. Output is the median slope from all pairs slopes. It is known for its resistance to outliers.

## <span id="notes">NOTES</span>

## REFERENCES

<https://en.wikipedia.org/wiki/Theil-Sen_estimator>

## <span id="author">AUTHOR</span>

Yann Chemin, IWMI, Sri Lanka.

## SOURCE CODE

Available at: [i.theilsen source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.theilsen) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.theilsen))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
