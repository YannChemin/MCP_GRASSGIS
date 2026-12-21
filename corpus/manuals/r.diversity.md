<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.diversity*** - Calculate diversity indices based on a moving window using r.li packages

## KEYWORDS

[raster](raster.html)

## SYNOPSIS

<div id="name">

**r.diversity**  

</div>

**r.diversity --help**  

<div id="synopsis">

**r.diversity** \[-**t**\] **input**=*name* **prefix**=*name* \[**alpha**=*alpha value for Renyi entropy*\[,*alpha value for Renyi entropy*,...\]\] \[**size**=*moving window*\[,*moving window*,...\]\] \[**method**=*method*\[,*method*,...\]\] \[**exclude**=*exclude method*\[,*exclude method*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Preserve configuration files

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

**prefix**=*name* **\[required\]**  
Prefix for output raster map(s)

**alpha**=*alpha value for Renyi entropy\[,*alpha value for Renyi entropy*,...\]*  
Order of generalized entropy (\> 0.0; undefined for 1.0)

**size**=*moving window\[,*moving window*,...\]*  
Size of processing window (odd number only)

Default: *3*

**method**=*method\[,*method*,...\]*  
Name of methods to use

Options: *simpson, shannon, pielou, renyi*

Default: *simpson,shannon,pielou,renyi*

**exclude**=*exclude method\[,*exclude method*,...\]*  
Exclude methods

Options: *simpson, shannon, pielou, renyi*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.diversity* calculates selected diversity indices by calling various *r.li* commands.

This script uses the Pielou, Renyi, Shannon and Simpson indices. The output is a map for each index.

## <span id="notes">NOTES</span>

The user does not need to create a "conf" file with *r.li.setup* because this file will be created automatically by the script.  
In **size** option it is possible use more values: the user can set more values with comma (,) and a range with minus (-).  
If you calculate Renyi entropy remember to add the **alpha** option. Alpha option support single and multi values but not a range.  
If the input raster contains NULL value cells, *r.diversity* returns -1 for these cells.  
If the user wants to keep NULL values instead, run subsequently on the resulting map:  

<div class="code">

    r.null map=my_map setnull=-1

</div>

## <span id="examples">EXAMPLES</span>

To calculate the set of indices from a NDVI map, with a moving window of 3 x 3 pixel, run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity alpha=0.5

</div>

To calculate the set of indices from a NDVI map, with a moving window of 7 x 7 pixel, run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity alpha=0.5 size=7

</div>

To calculate only Pielou and Simpson indices from a NDVI map, with several moving window (3 x 3, 5 x 5, 7 x 7, 9 x 9), run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity size=3-9 method=pielou,simpson

</div>

To calculate all methods excluding Pielou from a NDVI map, with two moving window (3 x 3, 9 x 9), run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity size=3,9 exclude=pielou alpha=3

</div>

## <span id="see-also">SEE ALSO</span>

*[r.li](https://grass.osgeo.org/grass-stable/manuals/r.li.html), [r.li.pielou](https://grass.osgeo.org/grass-stable/manuals/r.li.pielou.html), [r.li.renyi](https://grass.osgeo.org/grass-stable/manuals/r.li.renyi.html), [r.li.shannon](https://grass.osgeo.org/grass-stable/manuals/r.li.shannon.html), [r.li.simpson](https://grass.osgeo.org/grass-stable/manuals/r.li.simpson.html)*

## <span id="authors">AUTHORS</span>

Luca Delucchi and Duccio Rocchini, Fondazione E. Mach (Italy)

## SOURCE CODE

Available at: [r.diversity source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.diversity) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.diversity))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
