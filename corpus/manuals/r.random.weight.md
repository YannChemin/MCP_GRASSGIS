<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.random.weight*** - Generates a binary raster layer with a random selection of raster cells depending on the weight of each cell in the input weight layer.

## KEYWORDS

[raster](raster.html), [sampling](topic_sampling.html), [random](keywords.html#random)

## SYNOPSIS

<div id="name">

**r.random.weight**  

</div>

**r.random.weight --help**  

<div id="synopsis">

**r.random.weight** \[-**sn**\] **weights**=*raster* **output**=*raster* \[**start**=*float*\] \[**end**=*float*\] \[**subsample**=*string*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Generate random seed (result is non-deterministic)

**-n**  
set non-selected values to 0 (default to NULL)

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

**weights**=*raster* **\[required\]**  
layer with weight

**output**=*raster* **\[required\]**  
output layer

**start**=*float*  
minimum weight

**end**=*float*  
maximum weight

**subsample**=*string*  
subsample

**seed**=*integer*  
set seed for random number generation

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">Examples</a>
- <a href="#see-also" class="toc">See also</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.rand.weight* generates a binary raster layer with a random selection of raster cells which are assigned 1. The other cells are assigned NULL (or optionally 0). The change for a raster cell to get assigned a 1 (to get selected) depends on the weight (value) of that cell in the input weight layer.

By default the script is run setting a random seed every time. To ensure that your results are reproducible you can set the seed value under the 'Sample options' tab. See the 'Random number generator initialization' in the r.mapcalc helpfile for more details.

You can play with the probability for a cell to be selected by changing the minimum and/or maximum weights. The script will give a warning if the user defined minimum \> minimum raster value or if the user defined maximum is smaller then the maximum raster value. The script will still run as the user may have set this values intentionally.

You can also set the total number of sample points to be selected using the under the 'Sample options' tab. This can be done using an absolute number or as percentage (see the help file of the r.random function for more details).

## <span id="examples">Examples</span>

See [here](https://pvanb.wordpress.com/2014/05/30/weighted_random_sample_of_raster_layer/) for examples

## <span id="see-also">See also</span>

*[r.random](https://grass.osgeo.org/grass-stable/manuals/r.random.html), [r.random.cells](https://grass.osgeo.org/grass-stable/manuals/r.random.cells.html)*

## <span id="author">AUTHOR</span>

Paulo van Breugel, paulo at ecodiv.org

## SOURCE CODE

Available at: [r.random.weight source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.random.weight) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.random.weight))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
