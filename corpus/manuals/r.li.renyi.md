<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.li.renyi*** - Calculates Renyi's diversity index on a raster map

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [diversity index](keywords.html#diversity%20index)

## SYNOPSIS

<div id="name">

**r.li.renyi**  

</div>

**r.li.renyi --help**  

<div id="synopsis">

**r.li.renyi** **input**=*name* **config**=*name* **alpha**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**alpha**=*string* **\[required\]**  
Alpha value is the order of the generalized entropy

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

*r.li.renyi* calculates the "Renyi's diversity index" as:  
![r.li.renyi formula](r_li_renyi.png)  
with:

- **H**: Renyi entropy
- **alpha**: order of the generalized entropy
- **i**: patch type
- **S**: number of different patch types
- **p<span class="small"><span class="small">i</span></span>**: proportional abundance of patch type *i*

## <span id="notes">NOTES</span>

Do not use absolute path names for the **config** and **output** file/map parameters. If the "moving window" method was selected in **g.gui.rlisetup**, then the output will be a raster map, otherwise an ASCII file will be generated in the folder `C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\` (MS-Windows) or `$HOME/.grass8/r.li/output/` (GNU/Linux).

If the input raster map contains only NULL values then *r.li.renyi* returns NULL.

## <span id="examples">EXAMPLES</span>

To calculate Renyi's diversity index on map *my_map*, using *my_conf* configuration file (previously defined with *g.gui.rlisetup*) and saving results in *my_out*, run:

<div class="code">

    r.li.renyi input=my_map conf=my_conf output=my_out alpha=0.6

</div>

Forest map (Spearfish sample dataset) example:

<div class="code">

    g.region raster=landcover.30m -p
    r.mapcalc "forests = if(landcover.30m >= 41 && landcover.30m <= 43,1,null())"
    r.li.renyi input=forests conf=movwindow7 out=forests_renyi_mov7_a06 alpha=0.6
    r.univar forests_renyi_mov7_a06

</div>

Forest map (North Carolina sample dataset) example:

<div class="code">

    g.region raster=landclass96 -p
    r.mapcalc "forests = if(landclass96 == 5, 1, null() )"
    r.li.renyi input=forests conf=movwindow7 out=forests_renyi_mov7

    # verify
    r.univar forests_renyi_mov7
    r.to.vect input=forests output=forests type=area
    d.mon wx0
    d.rast forests_renyi_mov7
    d.vect forests type=boundary

</div>

## <span id="see-also">SEE ALSO</span>

*[r.li](r.li.html) (package overview), [g.gui.rlisetup](g.gui.rlisetup.html)*

## <span id="references">REFERENCES</span>

McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. ([PDF](https://doi.org/10.2737/PNW-GTR-351))

## <span id="authors">AUTHORS</span>

Luca Delucchi and Duccio Rocchini, Fondazione E. Mach (Italy), based on the *r.li.shannon* code developed by Serena Pallecchi, student of Computer Science University of Pisa (Italy).

## SOURCE CODE

Available at: [r.li.renyi source code](https://github.com/OSGeo/grass/tree/main/raster/r.li/r.li.renyi) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.li/r.li.renyi))

Latest change: Tuesday Apr 29 06:19:47 2025 in commit: 12f893be22c8aeda9b048070dde6a4a230791e2a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
