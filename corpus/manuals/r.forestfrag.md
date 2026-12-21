<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.forestfrag*** - Computes the forest fragmentation index (Riitters et al. 2000)

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [forest](keywords.html#forest), [fragmentation index](keywords.html#fragmentation%20index), [Riitters](keywords.html#Riitters)

## SYNOPSIS

<div id="name">

**r.forestfrag**  

</div>

**r.forestfrag --help**  

<div id="synopsis">

**r.forestfrag** \[-**rtsa**\] **input**=*name* **output**=*name* \[**size**=*number*\] \[**pf**=*name*\] \[**pff**=*name*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**window**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Set computational region to input raster map

**-t**  
Keep Pf and Pff maps

**-s**  
Run r.report on output map

**-a**  
Trim the output map to avoid border effects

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
Name of forest raster map (where forest=1, non-forest=0)

**output**=*name* **\[required\]**  
Name for output raster map

**size**=*number*  
Moving window size (odd number)

Options: *3-*

Default: *3*

**pf**=*name*  
Name for output Pf (forest area density) raster map

Proportion of area which is forested (amount of forest)

**pff**=*name*  
Name for output Pff (forest connectivity) raster map

Conditional probability that neighboring cell is forest

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**window**=*integer*  
This option is deprecated, use the option size instead

Options: *3-*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.forestfrag* Computes the forest fragmentation following the methodology proposed by Riitters et al. (2000). See [this article](https://www.ecologyandsociety.org/vol4/iss2/art3/) for a detailed explanation.

It follows a "sliding window" algorithm with overlapping windows. The amount of forest and its occurrence as adjacent forest pixels within fixed-area "moving-windows" surrounding each forest pixel is measured. The window size is user-defined. The result is stored at the location of the center pixel. Thus, a pixel value in the derived map refers to "between-pixel" fragmentation around the corresponding forest location.

As input it requires a binary map with (1) forest and (0) non-forest. Obviously, one can replace forest any other land cover type. If one wants to exclude the influence of a specific land cover type, e.g., water bodies, it should be classified as no-data (NA) in the input map. See e.g., [blog post](https://pvanb.wordpress.com/2016/03/25/update-of-r-forestfrag-addon/).

Let *Pf* be the proportion of pixels in the window that are forested. Define *Pff* (strictly) as the proportion of all adjacent (cardinal directions only) pixel pairs that include at least one forest pixel, for which both pixels are forested. *Pff* thus (roughly) estimates the conditional probability that, given a pixel of forest, its neighbor is also forest. The classification model then identifies six fragmentation categories as:

<div class="code">

    interior:       Pf = 1.0
    patch:          Pf < 0.4
    transitional:   0.4 ≤ Pf < 0.6
    edge:           Pf ≥ 0.6 and Pf - Pff < 0
    perforated:     Pf ≥ 0.6 and Pf - Pff > 0
    undetermined:   Pf ≥ 0.6 and Pf = Pff

</div>

## <span id="notes">NOTES</span>

- The moving window size is user-defined (default=3) and must be an odd number. If an even number is given, the function will stop with an error message.
- No-data cells are ignored. This means that statistics at the raster edges are based on fewer cells (smaller) moving windows. If this is a problem, the user can choose to have the output raster trimmed with a number of raster cells equal to 1/2 \* the size of the moving window.
- The function respects the region. However, the user has the option to set the region to match the input layer.

## <span id="example">EXAMPLE</span>

In the North Carolina sample Location, set the computational region to match the land classification raster map:

<div class="code">

    g.region raster=landclass96

</div>

Then mark all cells which are forest as 1 and everything else as zero:

<div class="code">

    r.mapcalc "forest = if(landclass96 == 5, 1, 0)"

</div>

Use the new forest presence raster map to compute the forest fragmentation index with window size 7:

<div class="code">

    r.forestfrag input=forest output=fragmentation window=7

</div>

![r.forestfrag output with window size 7](r_forestfrag_window_7.png) ![r.forestfrag output with window size 11](r_forestfrag_window_11.png)

*Two forest fragmentation indices with window size 7 (left) and 11 (right) show how increasing window size increases the amount of edges.*

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.li](https://grass.osgeo.org/grass-stable/manuals/r.li.html)*

The addon is based on the [r.forestfrag.sh](https://grasswiki.osgeo.org/wiki/AddOns/GRASS_6#r.forestfrag) script, with as extra options user-defined moving window size, option to trim the region (by default it respects the region) and a better handling of no-data cells.

## <span id="references">REFERENCES</span>

Riitters, K., J. Wickham, R. O'Neill, B. Jones, and E. Smith. 2000. Global-scale patterns of forest fragmentation. Conservation Ecology 4(2): 3. \[online\] URL: <https://www.consecol.org/vol4/iss2/art3/>

## <span id="authors">AUTHORS</span>

Emmanuel Sambale (original shell version)  
Stefan Sylla (original shell version)  
Paulo van Breugel (Python version, user-defined moving window size)  
Vaclav Petras (major code clean up)

## SOURCE CODE

Available at: [r.forestfrag source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.forestfrag) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.forestfrag))

Latest change: Thursday Sep 17 09:20:44 2026 in commit: 5a189aa7e61e459174e3c122c305ca0b7883c462

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
