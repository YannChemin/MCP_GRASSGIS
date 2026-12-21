<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.fft*** - Fast Fourier Transform (FFT) for image processing.

## KEYWORDS

[imagery](imagery.html), [transformation](topic_transformation.html), [Fast Fourier Transform](keywords.html#Fast%20Fourier%20Transform)

## SYNOPSIS

<div id="name">

**i.fft**  

</div>

**i.fft --help**  

<div id="synopsis">

**i.fft** **input**=*name* **real**=*name* **imaginary**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**real**=*name* **\[required\]**  
Name for output real part arrays stored as raster map

**imaginary**=*name* **\[required\]**  
Name for output imaginary part arrays stored as raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.fft* is an image processing program based on the FFT algorithm given by Frigo et al. (1998), that processes a single input raster map layer (**input**) and constructs the real and imaginary Fourier components in frequency space.

## <span id="notes">NOTES</span>

The real and imaginary components are stored into the **real** and **imaginary** raster map layers. In these raster map layers the low frequency components are in the center and the high frequency components are toward the edges. The **input** need not be square. A color table is assigned to the resultant map layer.

The current geographic region and mask settings are respected when reading the input file. The presence of nulls or a mask will make the resulting fast Fourier transform invalid.

## <span id="example">EXAMPLE</span>

North Carolina example:

<div class="code">

    g.region raster=lsat7_2002_70
    i.fft input=lsat7_2002_70 real=lsat7_2002_70.real imaginary=lsat7_2002_70.imag

    # set region to resulting FFT output map (due to new FFT coordinate space):
    g.region raster=lsat7_2002_70.real -p
    d.mon x0
    d.rast lsat7_2002_70.real
    d.rast lsat7_2002_70.imag

</div>

## <span id="references">REFERENCES</span>

- M. Frigo and S. G. Johnson (1998): "FFTW: An Adaptive Software Architecture for the FFT". See [www.FFTW.org](https://fftw.org): FFTW is a C subroutine library for computing the Discrete Fourier Transform (DFT) in one or more dimensions, of both real and complex data, and of arbitrary input size.
- John A. Richards, 1986. Remote Sensing Digital Image Analysis, Springer-Verlag.
- Personal communication, between program author and Ali R. Vali, Space Research Center, [University of Texas](https://www.utexas.edu), Austin, 1990.

## <span id="see-also">SEE ALSO</span>

*[i.cca](i.cca.html), [g.gui.iclass](g.gui.iclass.html), [i.ifft](i.ifft.html), [i.pca](i.pca.html)*

## <span id="authors">AUTHORS</span>

David Satnik, GIS Laboratory, Central Washington University  
Glynn Clements (FFTW support)

## SOURCE CODE

Available at: [i.fft source code](https://github.com/OSGeo/grass/tree/main/imagery/i.fft) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.fft))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
