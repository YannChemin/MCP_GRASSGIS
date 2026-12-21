<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.surf.volcano*** - Creates an artificial surface resembling a seamount or cone volcano.

## KEYWORDS

[raster](raster.html)

## SYNOPSIS

<div id="name">

**r.surf.volcano**  

</div>

**r.surf.volcano --help**  

<div id="synopsis">

**r.surf.volcano** \[-**r**\] **output**=*name* \[**peak**=*float*\] \[**crater**=*float*\] \[**method**=*string*\] \[**friction**=*integer*\] \[**slope_steepness**=*float*\] \[**sigma**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Roughen the surface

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

**peak**=*float*  
Height of cone

Default: *1000.0*

**crater**=*float*  
Depth of crater below the cone

A larger (deeper) value here also means a wider crater.

Default: *0.0*

**method**=*string*  
Mathematical function for creating the mountain

Options: *polynomial, gaussian, lorentzian, logarithmic, exponential*

Default: *polynomial*

**polynomial**: 1/distance^n

**gaussian**: Gaussian function

**lorentzian**: Cauchy-Lorentz distribution

**logarithmic**: Logarithmic decay

**exponential**: Exponential decay

**friction**=*integer*  
Polynomial friction of distance, (the 'n' in 1/d^n)

Higher values generate steeper slopes. (only used with the polynomial method)

Options: *1-25*

Default: *6*

**slope_steepness**=*float*  
Slope steepness (used with all methods except polynomial)

For Gaussian: nearer to 0 is flatter, higher values generate steeper slopes. For Lorentzian, logarithmic, and exponential the opposite is true.

Default: *1.0*

**sigma**=*float*  
Surface roughness factor

Nearer to 0 is smoother, higher values make a rougher surface.

Default: *1.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.surf.volcano* creates an artificial surface resembling a seamount or cone volcano. The user can alter the size and shape of the mountain and optionally roughen its surface.

## <span id="notes">NOTES</span>

The friction of distance controls the shape of the mountain when using the default polynomial method. Higher values generate steeper slopes.

The *pseudo*-**kurtosis** factor is used with all other methods to control the slope steepness. For the Gaussian method setting the value nearer to zero creates a flatter surface, while higher values generate steeper slopes. For Lorentzian, logarithmic, and exponential methods the opposite is true.

The surface roughness factor controls the fixed standard deviation distance (**sigma**) used in the Gaussian random number generator. It is only used when the **-r** roughen surface flag is turned on. A value closer to zero makes a smoother surface, a higher value makes a rougher surface.

It is possible to set a negative value for the **peak** in order to create a pit.

## <span id="examples">EXAMPLES</span>

Create a simple Gaussian bell:

<div class="code">

    r.surf.volcano -r output=seamount method=gaussian

    # view in the display monitor
    r.colors seamount color=roygbiv
    d.rast seamount

    # render in 3D
    m.nviz.image elevation_map=seamount out=gaussian \
      perspective=10 resolution_fine=1 height=3500
    pnmtopng gaussian.ppm > gaussian.png

    # export to Matlab
    r.out.mat in=seamount out=seamount.mat

    # integrate into existing DEM
    r.mapcalc "seamount_dem = if(seamount > dem, seamount, dem)"
    r.colors seamount_dem color=srtm

</div>

<div align="center" style="margin: 10px">

<img src="r_surf_volcano_gaussian.jpg" data-border="0" />  
*Gaussian bell*

</div>

Create a roughened volcano with a crater:

<div class="code">

    r.surf.volcano -r output=volcano crater=250 --verbose
    r.relief in=volcano out=volcano.shade

</div>

Create a fancy 3D scene:

<div class="code">

    r.surf.volcano -r output=base_volcano peak=1000 crater=200
    r.surf.fractal output=base_fractal
    r.mapcalc "artificial_land = base_volcano*3.5 + base_fractal"

    m.nviz.image elevation_map=artificial_land out=volcano3D \
      perspective=25 resolution_fine=1 height=30000
    pnmtopng volcano3D.ppm > volcano3D.png

</div>

<div align="center" style="margin: 10px">

<img src="r_surf_volcano_volcano3D.jpg" data-border="0" />  
*Synthetic volcano from r.surf.volcano combined with fractal landscape from r.surf.fractal*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.surf.fractal](https://grass.osgeo.org/grass-stable/manuals/r.surf.fractal.html)  
[r.surf.gauss](https://grass.osgeo.org/grass-stable/manuals/r.surf.gauss.html)  
[r.surf.random](https://grass.osgeo.org/grass-stable/manuals/r.surf.random.html)*

## <span id="author">AUTHOR</span>

Hamish Bowman  
*Dept. of Geology  
University of Otago  
Dunedin, New Zealand*

## SOURCE CODE

Available at: [r.surf.volcano source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.surf.volcano) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.surf.volcano))

Latest change: Wednesday Sep 23 17:17:42 2026 in commit: a571e737bc7ea3d3d13e58ee31239dbfb05b4cb1

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
