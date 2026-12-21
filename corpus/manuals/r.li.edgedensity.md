<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.li.edgedensity*** - Calculates edge density index on a raster map, using a 4 neighbour algorithm

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.li.edgedensity**  

</div>

**r.li.edgedensity --help**  

<div id="synopsis">

**r.li.edgedensity** \[-**b**\] **input**=*name* **config**=*name* **output**=*name* \[**patch_type**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Exclude border edges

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

**output**=*name* **\[required\]**  
Name for output raster map

**patch_type**=*string*  
The value of the patch type

It can be integer, double or float; it will be changed in function of map type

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

*r.li.edgedensity* calculates:

- the density of all edges of patch type *k* ![r.li.edgedensity formula 1](r_li_edgedensity_formula_1.png) , or
- the density of all edges in the sampling area if *k* is not specified, ![r.li.edgedensity formula 2](r_li_edgedensity_formula_2.png)

with:

- **k**: patch type
- **m**: number of patch types
- **n**: number of edge segments of patch type k
- **e<span class="small"><span class="small">ik</span></span>** :total edge length in the landscape involving patch type k
- **Area**: total landscape area

The unit is meters per hectare.

## <span id="notes">NOTES</span>

Do not use absolute path names for the **config** and **output** file/map parameters. If the "moving window" method was selected in **g.gui.rlisetup**, then the output will be a raster map, otherwise an ASCII file will be generated in the folder `C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\` (MS-Windows) or `$HOME/.grass8/r.li/output/` (GNU/Linux).

If the input raster map contains only NULL values then *r.li.edgedensity* consider to have 0 patches.  
If area is 0 *r.li.edgedensity* returns NULL; this is only possible if input raster is masked.

## <span id="examples">EXAMPLES</span>

To calculate the edge density index on map *my_map*, using *my_conf* configuration file (previously defined with *g.gui.rlisetup*) and saving results in *my_out*, run:

<div class="code">

    r.li.edgedensity input=my_map conf=my_conf output=my_out

</div>

To calculate edge density index of patch_type 34, using "my_conf" configuration file and on map "my_map", saving results in "my_out" file run:  

<div class="code">

    r.li.edgedensity input=my_map conf=my_conf output=my_out patch_type=34

</div>

Forest map (Spearfish sample dataset) example:

<div class="code">

    g.region raster=landcover.30m -p
    r.mapcalc "forests = if(landcover.30m >= 41 && landcover.30m <= 43,1,null())"
    r.li.edgedensity input=forests conf=movwindow7 out=forests_edgedens_mov7
    r.univar forests_edgedens_mov7

</div>

Forest map (North Carolina sample dataset) example:

<div class="code">

    g.region raster=landclass96 -p
    r.mapcalc "forests = if(landclass96 == 5, 1, null() )"
    r.li.edgedensity input=forests conf=movwindow7 out=forests_edgedensity_mov7

    # verify
    r.univar forests_edgedensity_mov7
    r.to.vect input=forests output=forests type=area
    d.mon wx0
    d.rast forests_edgedensity_mov7
    d.vect forests type=boundary

</div>

## <span id="see-also">SEE ALSO</span>

*[r.li](r.li.html) (package overview), [g.gui.rlisetup](g.gui.rlisetup.html)*

## <span id="references">REFERENCES</span>

McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. ([PDF](https://doi.org/10.2737/PNW-GTR-351))

## <span id="authors">AUTHORS</span>

Serena Pallecchi, student of Computer Science University of Pisa (Italy).  
Commission from Faunalia Pontedera (PI), Italy (www.faunalia.it)  
Markus Metz

## SOURCE CODE

Available at: [r.li.edgedensity source code](https://github.com/OSGeo/grass/tree/main/raster/r.li/r.li.edgedensity) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.li/r.li.edgedensity))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
