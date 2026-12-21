<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.li.mpa*** - Calculates mean pixel attribute index on a raster map

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.li.mpa**  

</div>

**r.li.mpa --help**  

<div id="synopsis">

**r.li.mpa** **input**=*name* **config**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

*r.li.mpa* (mean pixel attribute) calculates the average value of the attribute of all the non-null cells in the sampling area as:  
![rlimpa formula](rlimpa_formula.png)  
with:  

- **i**: attribute
- **m**: number of non-null attributes in the sampling area
- **w<span class="small"><span class="small">i</span></span>**: number of cells of attribute i
- **size**: size of sampling area (in cells)

## <span id="notes">NOTES</span>

Do not use absolute path names for the **config** and **output** file/map parameters. If the "moving window" method was selected in **g.gui.rlisetup**, then the output will be a raster map, otherwise an ASCII file will be generated in the folder `C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\` (MS-Windows) or `$HOME/.grass8/r.li/output/` (GNU/Linux).

If the input raster map contains only NULL values then *r.li.mpa* considers to have 0 patches.  
If area is 0 *r.li.mpa* returns -1; it is possible only if the raster is masked  
If you want to change these -1 values to NULL, run subsequently on the resulting map:

<div class="code">

    r.null setnull=-1 input=my_map

</div>

after index calculation.

## <span id="examples">EXAMPLES</span>

To calculate the mean pixel attribute index on map *my_map*, using *my_conf* configuration file (previously defined with *g.gui.rlisetup*) and saving results in *my_out*, run:

<div class="code">

    r.li.mpa input=my_map conf=my_conf output=my_out

</div>

Forest map (Spearfish sample dataset) example:

<div class="code">

    g.region raster=landcover.30m -p
    r.mapcalc "forests = if(landcover.30m >= 41 && landcover.30m <= 43,1,null())"
    r.li.mpa input=forests conf=movwindow7 out=forests_mpa_mov7
    r.univar forests_mpa_mov7

</div>

Forest map (North Carolina sample dataset) example:

<div class="code">

    g.region raster=landclass96 -p
    r.mapcalc "forests = if(landclass96 == 5, 1, null() )"
    r.li.mpa input=forests conf=movwindow7 out=forests_mpa_mov7

    # verify
    r.univar forests_mpa_mov7
    r.to.vect input=forests output=forests type=area
    d.mon wx0
    d.rast forests_mpa_mov7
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

Available at: [r.li.mpa source code](https://github.com/OSGeo/grass/tree/main/raster/r.li/r.li.mpa) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.li/r.li.mpa))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
