<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.gradient*** - Create a gradient map

## KEYWORDS

[raster](raster.html), [gradient](topic_gradient.html)

## SYNOPSIS

<div id="name">

**r.gradient**  

</div>

**r.gradient --help**  

<div id="synopsis">

**r.gradient** **output**=*name* **direction**=*string* **range**=*integer*\[,*integer*,...\] \[**percentile**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

**direction**=*string* **\[required\]**  
The direction of gradient

Options: *N-S, S-N, W-E, E-W, NW-SE, NE-SW*

**range**=*integer\[,*integer*,...\]* **\[required\]**  
Minimum and maximum values of gradient

**percentile**=*float*  
Percentile to calculate (only for oblique gradient)

Options: *0-100*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.gradient* create a gradient map. It is able to create horizontal, vertical and oblique gradient.

## <span id="examples">EXAMPLES</span>

To calculate vertical gradient from North to South

<div class="code">

      r.gradient output=gradient_ns range=0,50 direction=N-S
      

</div>

To calculate horizontal gradient from East to West

<div class="code">

      r.gradient output=gradient_ea range=10,20 direction=E-W
      

</div>

To calculate oblique gradient from North-East to South-West you have to set also the *percentile* option to set the slope of the gradient.

<div class="code">

      r.gradient output=gradient_oblique range=10,20 direction=NE-SW
      

</div>

## <span id="authors">AUTHORS</span>

Luca Delucchi, Fondazione E. Mach (Italy)

Thanks to Johannes Radinger for the code of horizontal and vertical gradient

## SOURCE CODE

Available at: [r.gradient source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.gradient) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.gradient))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
