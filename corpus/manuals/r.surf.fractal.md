<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.surf.fractal*** - Creates a fractal surface of a given fractal dimension.

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [fractal](keywords.html#fractal)

## SYNOPSIS

<div id="name">

**r.surf.fractal**  

</div>

**r.surf.fractal --help**  

<div id="synopsis">

**r.surf.fractal** **output**=*name* \[**dimension**=*float*\] \[**number**=*integer*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**dimension**=*float*  
Fractal dimension of surface (2 \< D \< 3)

Default: *2.05*

**number**=*integer*  
Number of intermediate images to produce

Default: *0*

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**r.surf.fractal** creates a fractal surface of a given fractal dimension. It uses the spectral synthesis method. The module can create intermediate layers showing the build up of different spectral coefficients (see Saupe, pp.106-107 for an example of this).

This module generates naturally looking synthetical elevation models (DEM).

## <span id="note">NOTE</span>

This module requires the [FFTW library](https://fftw.org) for computing Discrete Fourier Transforms.

## <span id="example">EXAMPLE</span>

Generate surface using fractals in selected region, set color table and display with shade.

<div class="code">

    g.region -p raster=elevation

    r.surf.fractal output=fractals

    r.colors map=fractals color=byr
    r.relief input=fractals output=fractals_shade

    d.mon wx0
    d.shade shade=fractals_shade color=fractals b=50

</div>

![Artificial surface created with fractals](r_surf_fractal_simple.png)  
Artificial surface created with fractals  

Compare results when using different fractal dimensions:

<div class="code">

    # D=2.0005
    g.region -dp
    r.surf.fractal out=dem_d2_0005 dim=2.0005
    r.info -r dem_d2_0005
    r.mapcalc "dem_d2_0005_final = 1.0 * dem_d2_0005 + abs(min(dem_d2_0005))"
    r.colors dem_d2_0005_final color=terrain
    r.slope.aspect dem_d2_0005_final aspect=dem_d2_0005_final_as

    # D=2.90
    r.surf.fractal out=dem_d2_90 dim=2.90
    r.info -r dem_d2_90
    r.mapcalc "dem_d2_90_final = 1.0 * dem_d2_90 + abs(min(dem_d2_90))"
    r.colors dem_d2_90_final color=terrain
    r.slope.aspect dem_d2_90_final aspect=dem_d2_90_final_as

</div>

![Artificial DEMs created with fractals](r_surf_fractal.jpg)  
Artificial DEMs created with fractals:  
top: fractal dimension d=2.0005 (left: elevation map, right: aspect map)  
top: fractal dimension d=2.90 (left: elevation map, right: aspect map)

## <span id="references">REFERENCES</span>

Saupe, D. (1988) Algorithms for random fractals, in Barnsley M., Devaney R., Mandelbrot B., Peitgen, H-O., Saupe D., and Voss R. (1988) The Science of Fractal Images, Ch. 2, pp.71-136. London: Springer-Verlag.

## <span id="see-also">SEE ALSO</span>

*[r.surf.contour](r.surf.contour.html), [r.surf.idw](r.surf.idw.html), [r.surf.gauss](r.surf.gauss.html), [r.surf.random](r.surf.random.html), [v.surf.idw](v.surf.idw.html), [v.surf.rst](v.surf.rst.html)*

## <span id="author">AUTHOR</span>

Jo Wood, Midlands Regional Research Laboratory (ASSIST), University of Leicester

## SOURCE CODE

Available at: [r.surf.fractal source code](https://github.com/OSGeo/grass/tree/main/raster/r.surf.fractal) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.surf.fractal))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
