<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.li.cwed*** - Calculates contrast weighted edge density index on a raster map

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.li.cwed**  

</div>

**r.li.cwed --help**  

<div id="synopsis">

**r.li.cwed** **input**=*name* **config**=*name* **path**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**config**=*name* **\[required\]**  
Configuration file

**path**=*name* **\[required\]**  
Name of file that contains the weight to calculate the index

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.li.cwed* (contrast weighted edge density) calculates the edge density between patch types specified:

![rlicwed formula](rlicwed_formula.png)

with:

- **k**: attribute
- **m**: number of non-null attributes in the sampling area
- **e<span class="small"><span class="small">ik</span></span>**: total length of edge in landscape between patch types i and k
- **d<span class="small"><span class="small">ik</span></span>**: dissimilarity (edge contrast weight) between patch types i and k
- **Area**: total landscape area

The input file contains a row for each couple of patch type that we want to consider in the calculation. Each row must be saved using this syntax:  
<span class="small">patchType1,patchType2,dissimilarityBetweenPatchType1andPatchType2</span>

## <span id="notes">NOTES</span>

Do not use absolute path names for the **config** and **output** file/map parameters. If the "moving window" method was selected in **g.gui.rlisetup**, then the output will be a raster map, otherwise an ASCII file will be generated in the folder `C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\` (MS-Windows) or `$HOME/.grass8/r.li/output/` (GNU/Linux).

If the sample area contains only NULL values it is considered to have 0 patch and CWED=0. If Area is 0 *r.li.cwed* returns -1. This is only possible if the map is masked.  
If you want to change these -1 values to NULL, run subsequently on the resulting map:

<div class="code">

    r.null setnull=-1 input=my_map

</div>

after index calculation.

## <span id="examples">EXAMPLES</span>

To calculate the contrast weighted edge density index on map *my_map*, using *my_conf* configuration file (previously defined with *g.gui.rlisetup*) and saving results in *my_out*, run:

<div class="code">

    r.li.cwed input=my_map conf=my_conf output=my_out \
              path=/path/to/weights.csv

</div>

  
Example for input "weights.csv" file:

    12,16,0.65
    44,123,0.32
    56,12,0.54
    23,66,0.99

## <span id="see-also">SEE ALSO</span>

*[r.li](r.li.html) (package overview), [g.gui.rlisetup](g.gui.rlisetup.html)*

## <span id="references">REFERENCES</span>

McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. ([PDF](https://doi.org/10.2737/PNW-GTR-351))

## <span id="authors">AUTHORS</span>

Serena Pallecchi, student of Computer Science University of Pisa (Italy).  
Commission from Faunalia Pontedera (PI), Italy (www.faunalia.it)  
Markus Metz

## SOURCE CODE

Available at: [r.li.cwed source code](https://github.com/OSGeo/grass/tree/main/raster/r.li/r.li.cwed) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.li/r.li.cwed))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
