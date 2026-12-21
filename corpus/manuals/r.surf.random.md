<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.surf.random*** - Produces a raster surface map of uniform random deviates with defined range.

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [random](keywords.html#random)

## SYNOPSIS

<div id="name">

**r.surf.random**  

</div>

**r.surf.random --help**  

<div id="synopsis">

**r.surf.random** \[-**i**\] **output**=*name* \[**min**=*float*\] \[**max**=*float*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Create an integer raster map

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

**min**=*float*  
Minimum random value

Default: *0*

**max**=*float*  
Maximum random value

Default: *100*

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**r.surf.random** produces a raster map layer of uniform random deviates whose range can be expressed by the user. It is essentially the same as *r.surf.gauss*, but uses a linear random number generator instead. It uses the random number generator drand48() or rand(), depending on the user's platform.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region -p n=228500 s=215000 w=630000 e=645000 res=10
    r.surf.random out=random min=0 max=100

    # check result
    r.univar random

</div>

<div align="center" style="margin: 10px">

[<img src="r_surf_random.jpg" data-border="0" width="600" height="293" alt="r.random.surface example (min: 10; max: 100)" />](r_surf_random.jpg)  
*Figure: Random surface example (min: 10; max: 100)*

</div>

With the histogram tool the cell values versus count can be shown.

<div align="center" style="margin: 10px">

[<img src="r_surf_random_hist.png" data-border="0" width="600" height="280" alt="r.random.surface example histogram (min: 10; max: 100)" />](r_surf_random_hist.png)  
*Figure: Histogram of random surface example (min: 10; max: 100)*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.random.surface](r.random.surface.html), [r.surf.contour](r.surf.contour.html), [r.surf.fractal](r.surf.fractal.html), [r.surf.gauss](r.surf.gauss.html), [r.surf.idw](r.surf.idw.html), [v.surf.rst](v.surf.rst.html)*

## <span id="author">AUTHOR</span>

Jo Wood  
Midlands Regional Research Laboratory (ASSIST)  
University of Leicester  
*October 1991*

## SOURCE CODE

Available at: [r.surf.random source code](https://github.com/OSGeo/grass/tree/main/raster/r.surf.random) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.surf.random))

Latest change: Wednesday Oct 21 22:33:12 2026 in commit: 3c7208d6a93017ca05f9e7a79f8325620c998994

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
