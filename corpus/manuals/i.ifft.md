<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ifft*** - Inverse Fast Fourier Transform (IFFT) for image processing.

## KEYWORDS

[imagery](imagery.html), [transformation](topic_transformation.html), [Fast Fourier Transform](keywords.html#Fast%20Fourier%20Transform)

## SYNOPSIS

<div id="name">

**i.ifft**  

</div>

**i.ifft --help**  

<div id="synopsis">

**i.ifft** **real**=*name* **imaginary**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**real**=*name* **\[required\]**  
Name of input raster map (image fft, real part)

**imaginary**=*name* **\[required\]**  
Name of input raster map (image fft, imaginary part

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ifft* is an image processing program based on the algorithm given by Frigo et al. (1998), that converts real and imaginary frequency space images (produced by *[i.fft](i.fft.html)*) into a normal image.

## <span id="notes">NOTES</span>

The current mask is respected when reading the real and imaginary component files; thus, creating a mask is a primary step for selecting the portion of the frequency space data to be included in the inverse transform. The module *[wxGUI vector digitizer](wxGUI.vdigit.html)* can be used to create masks while viewing the real or imaginary component image. Alternatively *r.circle* can be used to generate high-, low- and donut filters specifying the DC point as circle/ring center. When *i.ifft* is executed, it (automatically) uses the same GRASS region definition setting that was used during the original transformation done with *[i.fft](i.fft.html)*.

## <span id="references">REFERENCES</span>

- M. Frigo and S. G. Johnson (1998): "FFTW: An Adaptive Software Architecture for the FFT". See [www.fftw.org](https://fftw.org/): FFTW is a C subroutine library for computing the Discrete Fourier Transform (DFT) in one or more dimensions, of both real and complex data, and of arbitrary input size.
- Richards, J.A (1986): **Remote Sensing Digital Image Analysis**, Springer-Verlag, 1986.
- Personal communication, between program author and Ali R. Vali, Space Research Center, University of Texas, Austin, 1990.

## <span id="see-also">SEE ALSO</span>

*[i.cca](i.cca.html), [g.gui.iclass](g.gui.iclass.html), [i.fft](i.fft.html), [i.pca](i.pca.html), [r.circle](r.circle.html), [wxGUI vector digitizer](wxGUI.vdigit.html)*

## <span id="authors">AUTHORS</span>

David Satnik, GIS Laboratory, Central Washington University  
Glynn Clements (FFTW support)

## SOURCE CODE

Available at: [i.ifft source code](https://github.com/OSGeo/grass/tree/main/imagery/i.ifft) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.ifft))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
