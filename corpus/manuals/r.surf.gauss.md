<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.surf.gauss*** - Generates a raster map using gaussian random number generator.  
Mean and standard deviation of gaussian deviates can be expressed by the user.

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [random](keywords.html#random)

## SYNOPSIS

<div id="name">

**r.surf.gauss**  

</div>

**r.surf.gauss --help**  

<div id="synopsis">

**r.surf.gauss** **output**=*name* \[**mean**=*float*\] \[**sigma**=*float*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**mean**=*float*  
Distribution mean

Default: *0.0*

**sigma**=*float*  
Standard deviation

Default: *1.0*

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

*r.surf.gauss* produces a raster map of Gaussian deviates whose mean and standard deviation can be expressed by the user. It uses a Gaussian random number generator. It is essentially the same as *[r.surf.random](r.surf.random.html)*, but uses a Gaussian random number generator instead.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region -p n=228500 s=215000 w=630000 e=645000 res=10
    r.surf.gauss out=gauss mean=0 sigma=10

    # check result
    r.univar gauss

</div>

<div align="center" style="margin: 10px">

[<img src="r_surf_gauss.jpg" data-border="0" width="600" height="295" alt="r.surf.gauss example (mean: 0; sigma: 10)" />](r_surf_gauss.jpg)  
*Figure: Random Gaussian surface example (mean: 0; sigma: 10)*

</div>

With the histogram tool the cell values versus count can be shown.

<div align="center" style="margin: 10px">

[<img src="r_surf_gauss_hist.png" data-border="0" width="600" height="275" alt="r.surf.gauss example histogram (mean: 0; sigma: 10)" />](r_surf_gauss_hist.png)  
*Figure: Histogram of random Gaussian surface example (mean: 0; sigma: 10)*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.surf.contour](r.surf.contour.html), [r.surf.fractal](r.surf.fractal.html), [r.surf.idw](r.surf.idw.html), [r.surf.random](r.surf.random.html), [v.surf.rst](v.surf.rst.html)*

## <span id="author">AUTHOR</span>

Jo Wood, [ASSIST's home](https://web.archive.org/web/20070707015520/http://www.le.ac.uk/assist/index.html)

## SOURCE CODE

Available at: [r.surf.gauss source code](https://github.com/OSGeo/grass/tree/main/raster/r.surf.gauss) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.surf.gauss))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
