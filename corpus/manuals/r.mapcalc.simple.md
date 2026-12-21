<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mapcalc.simple*** - Calculates a new raster map from a simple r.mapcalc expression.

## KEYWORDS

[raster](raster.html), [algebra](topic_algebra.html), [simple](keywords.html#simple)

## SYNOPSIS

<div id="name">

**r.mapcalc.simple**  

</div>

**r.mapcalc.simple --help**  

<div id="synopsis">

**r.mapcalc.simple** \[-**sqc**\] **expression**=*string* \[**a**=*name*\] \[**b**=*name*\] \[**c**=*name*\] \[**d**=*name*\] \[**e**=*name*\] \[**f**=*name*\] **output**=*name* \[**seed**=*integer*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Generate random seed (result is non-deterministic)

**-q**  
Quote the map names

**-c**  
Case sensitive variable names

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

**expression**=*string* **\[required\]**  
Formula (e.g. A-B or A\*C+B)

**a**=*name*  
Name of input A raster map

**b**=*name*  
Name of input B raster map

**c**=*name*  
Name of input C raster map

**d**=*name*  
Name of input D raster map

**e**=*name*  
Name of input E raster map

**f**=*name*  
Name of input F raster map

**output**=*name* **\[required\]**  
Name for output raster map

**seed**=*integer*  
Seed for rand() function

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-examples" class="toc">Basic examples</a>
  - <a href="#example-expressions" class="toc">Example expressions</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mapcalc.simple* provides a wrapper to *r.mapcalc*. Up to 6 maps can be combined using simple expressions.

The general syntax for the **expression** follows *[r.mapcalc](r.mapcalc.html)* expression format, for example, `A + B` or `exp(A + B)` are valid. The variables A, B, ..., F represent raster maps which are provided as options **a**, **b**, ..., **f**.

The result name, i.e. the output raster map, is provided using the option **output** and, unlike *r.mapcalc* it is not part of the expression.

This module is meant for convenience (for users and programmers) while the *r.mapcalc* module is a better choice for more complex expressions and advanced usage.

## <span id="notes">NOTES</span>

Differences to *r.mapcalc* module:

- The input raster map names and the output map raster name are separate from the expression (formula) which uses generic variable names (A, B, C, ...).
- The output raster name is not included in the expression.
- The expression is expected to be a single short one liner without the function `eval()`.

Differences to *r.mapcalc.simple* module in GRASS GIS 5 and 6:

- The primary purpose is not being a GUI front end to *r.mapcalc*, but a wrapper which allows easy building of interfaces to *r.mapcalc* (including GUIs).
- Whitespace (most notably spaces) are allowed (in the same way as for *r.mapcalc*).
- The variable names are case-insensitive to allow the original uppercase as well as lowercase as in option names (unless the **-c** flag is used).
- Option names for each map are just one letter (not amap, etc.).
- Output option name is **output** as for other modules (not outfile).
- Raster map names can be optionally quoted (the **-q** flag).
- There is no expert mode (which was just running *r.mapcalc*).
- The **expression** option is first, so it is possible to omit its name in the command line (just like with *r.mapcalc*).
- Overwriting of outputs is done in the same way as with other modules, so there is no flag to not overwrite outputs.

## <span id="examples">EXAMPLES</span>

### <span id="basic-examples">Basic examples</span>

<div class="code">

    r.mapcalc.simple expression="0" output=zeros
    r.mapcalc.simple expression="1" output=ones
    r.mapcalc.simple expression="2" output=twos

</div>

<div class="code">

    r.mapcalc.simple expression="A + B + C" a=zeros b=ones c=twos output=result1

</div>

<div class="code">

    r.mapcalc.simple expression="(A * B) / 2 + 3 * C" a=zeros b=ones c=twos output=result2

</div>

<div align="center" style="margin: 10px">

<img src="r_mapcalc_simple.png" width="594" height="495" />  
*Figure: r.mapcalc.simple graphical user interface*

</div>

### <span id="example-expressions">Example expressions</span>

Addition:

<div class="code">

    A + B

</div>

No spaces around operators are not recommended for readability, but allowed in the expression:

<div class="code">

    A+B

</div>

More complex expression with a function:

<div class="code">

    exp(A+C)+(B-2)*7

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](r.mapcalc.html), [r3.mapcalc](r3.mapcalc.html), [t.rast.mapcalc](t.rast.mapcalc.html), [g.region](g.region.html)*

## <span id="authors">AUTHORS</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)  
Michael Barton, Arizona State University (updated to GRASS 5.7)  
R. Brunzema (original 5.0 Bash version)

## SOURCE CODE

Available at: [r.mapcalc.simple source code](https://github.com/OSGeo/grass/tree/main/scripts/r.mapcalc.simple) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.mapcalc.simple))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
