<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.li.patchdensity*** - Calculates patch density index on a raster map, using a 4 neighbour algorithm

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.li.patchdensity**  

</div>

**r.li.patchdensity --help**  

<div id="synopsis">

**r.li.patchdensity** **input**=*name* **config**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

*r.li.patchdensity* calculates the "patch density index", the number of patches per square kilometer, as:

<div class="code">

    PD = Npatch / A

</div>

with:

- **A**:sampling area size
- **Npatch**: number of patches

This index is calculated using a 4 neighbour algorithm, diagonal cells are ignored when tracing a patch.

## <span id="notes">NOTES</span>

Do not use absolute path names for the **config** and **output** file/map parameters. If the "moving window" method was selected in **g.gui.rlisetup**, then the output will be a raster map, otherwise an ASCII file will be generated in the folder `C:\Users\userxy\AppData\Roaming\GRASS8\r.li\output\` (MS-Windows) or `$HOME/.grass8/r.li/output/` (GNU/Linux).

A sample area of only NULL values is considered to have zero patches, that is, the result is always ≥ 0.

## <span id="examples">EXAMPLES</span>

To calculate patch density index on map *my_map*, using *my_conf* configuration file (previously defined with *g.gui.rlisetup*) and saving results in *my_out*, run:

<div class="code">

    r.li.patchdensity input=my_map conf=my_conf output=my_out

</div>

Example for Spearfish forest areas:

<div class="code">

    g.region raster=landcover.30m -p
    # extract forested areas:
    r.category landcover.30m
    r.mapcalc "forests = if(landcover.30m >= 41 && landcover.30m <= 43, 1, null())"

    # patch density (7x7 moving window defined in g.gui.rlisetup):
    r.li.patchdensity forests conf=movwindow7 out=forests_p_dens7
    r.univar forests_p_dens7
    d.rast.leg forests_p_dens7

    r.to.vect forests out=forests feature=area
    d.vect forests type=boundary

</div>

Forest map (North Carolina sample dataset) example:

<div class="code">

    g.region raster=landclass96 -p
    r.mapcalc "forests = if(landclass96 == 5, 1, null() )"
    r.li.patchdensity input=forests conf=movwindow7 out=forests_patchdensity_mov7

    # verify
    r.univar forests_patchdensity_mov7
    r.to.vect input=forests output=forests type=area
    d.mon wx0
    d.rast forests_patchdensity_mov7
    d.vect forests type=boundary

</div>

## <span id="see-also">SEE ALSO</span>

*[r.li](r.li.html) (package overview), [g.gui.rlisetup](g.gui.rlisetup.html)*

## <span id="references">REFERENCES</span>

McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. ([PDF](https://doi.org/10.2737/PNW-GTR-351))

## <span id="authors">AUTHORS</span>

Michael Shapiro - CERL (patch identification)  
Markus Metz (statistics)

## SOURCE CODE

Available at: [r.li.patchdensity source code](https://github.com/OSGeo/grass/tree/main/raster/r.li/r.li.patchdensity) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.li/r.li.patchdensity))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
