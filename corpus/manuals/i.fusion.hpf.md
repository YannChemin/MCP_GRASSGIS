<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.fusion.hpf*** - Fusing high resolution panchromatic and low resolution multi-spectral data based on the High-Pass Filter Addition technique (Gangkofner, 2008).

## KEYWORDS

[imagery](imagery.html), [fusion](topic_fusion.html), [sharpening](keywords.html#sharpening), [high pass filter](keywords.html#high%20pass%20filter), [HPFA](keywords.html#HPFA)

## SYNOPSIS

<div id="name">

**i.fusion.hpf**  

</div>

**i.fusion.hpf --help**  

<div id="synopsis">

**i.fusion.hpf** \[-**l2ca**\] **pan**=*name* **msx**=*name*\[,*name*,...\] **suffix**=*basename* \[**ratio**=*float*\] \[**center**=*string*\] \[**center2**=*string*\] \[**modulation**=*string*\] \[**modulation2**=*string*\] \[**trim**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Linearly match histogram of Pan-sharpened output to Multi-Spectral input

Default: Quantile scaling

**-2**  
2-Pass Processing (recommended) for large resolution ratio (\>=5.5)

**-c**  
Match color table of Pan-Sharpened output to Multi-Spectral input

**-a**  
Align output to pan band

Default: set resolution from pan band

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

**pan**=*name* **\[required\]**  
High resolution Panchromatic image

**msx**=*name\[,*name*,...\]* **\[required\]**  
Low resolution Multi-Spectral image(s)

**suffix**=*basename* **\[required\]**  
Suffix for output image(s)

Names of Pan-Sharpened image(s) will end with this suffix

Default: *hpf*

**ratio**=*float*  
Custom ratio

Custom ratio overriding standard calculation

Options: *1.0-10.0*

**center**=*string*  
Center cell value

Center cell value of the High-Pass-Filter

Options: *low, mid, high*

Default: *low*

**center2**=*string*  
2nd Pass center cell value

Center cell value for the second High-Pass-Filter (use -2 flag)

Options: *low, mid, high*

Default: *low*

**modulation**=*string*  
Modulation level

Modulation level weighting the HPF image determining crispness

Options: *min, mid, max*

Default: *mid*

**modulation2**=*string*  
2nd Pass modulation level (use -2 flag)

Modulation level weighting the second HPF image determining crispness (use -2 flag)

Options: *min, mid, max*

Default: *mid*

**min**: Minimum: 0.25

**mid**: Mid: 0.35

**max**: Maximum: 0.5

**trim**=*float*  
Trimming factor

Trim output border pixels by a factor of the pixel size of the low resolution image. A factor of 1.0 may suffice.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#background" class="toc">Background</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#pansharpening-of-one-band" class="toc">Pansharpening of one band</a>
  - <a href="#pansharpening-of-multiple-bands" class="toc">Pansharpening of multiple bands</a>
  - <a href="#north-carolina:-pansharpening-of-multiple-bands" class="toc">North Carolina: pansharpening of multiple bands</a>
  - <a href="#further-examples" class="toc">Further examples</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.fusion.hpf* is an implementation of the High Pass Filter Additive (HPFA) Fusion Technique. It combines high-resolution panchromatic data with lower resolution multispectral data, resulting in an output with both excellent detail and a realistic representation of original multispectral scene colors. The process involves a convolution using a High Pass Filter (HPF) on the high resolution data, then combining this with the lower resolution multispectral data. Optionally, a linear histogram matching technique is performed in a way that matches the resulting Pan-Sharpened image to the statistical mean and standard deviation of the original multi-spectral image.

### <span id="background">Background</span>

1.  Computing ratio of low (Multi-Spectral) to high (Panchromatic) resolutions
2.  High Pass Filtering the Panchromatic Image
3.  Resampling MSX image to the higher resolution
4.  Adding weighted High-Pass-Filetred image to the upsampled MSX image
5.  Optionally, matching histogram of Pansharpened image to the one of the original MSX image

<!-- -->

    Figure:
     ____________________________________________________________________________
    +                                                                            +
    | Pan Img ->  High Pass Filter  ->  HP Img                                   |
    |                                      |                                     |
    |                                      v                                     |
    | MSx Img ->  Weighting Factors ->  Weighted HP Img                          |
    |       |                              |                                     |
    |       |                              v                                     |
    |       +------------------------>  Addition to MSx Img  =>  Fused MSx Image |
    +____________________________________________________________________________+

Source: Gangkofner, 2008

## <span id="notes">NOTES</span>

- Grasping and testing the various parameters that define the High-Pass filter's kernel size and center value is a matter of short time.
- Works with any number and type of raster imagery (8-bit, 16-bit)
- The "black border" effect, possibly caused due to a non-perfect match of the high vs. the low resolution of the input images, can be trimmed out by using the `trim` option --a floating point "trimming factor" with which to multiply the pixel size of the low resolution image-- and shrink the extent of the output image.

## <span id="example">EXAMPLE</span>

The module is fairly easy to use. Arbitrary examples:

### <span id="pansharpening-of-one-band">Pansharpening of one band</span>

<div class="code">

    i.fusion.hpf pan=Panchromatic msx=Red

</div>

### <span id="pansharpening-of-multiple-bands">Pansharpening of multiple bands</span>

<div class="code">

    i.fusion.hpf pan=Panchromatic msx=Red,Green,Blue,NIR

</div>

### <span id="north-carolina:-pansharpening-of-multiple-bands">North Carolina: pansharpening of multiple bands</span>

Example using the North Carolina sample dataset, `landsat` mapset:

<div class="code">

    # pansharpening of R, G, B, NIR
    g.region raster=lsat7_2002_80 -p
    i.fusion.hpf pan=lsat7_2000_80 msx=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30,lsat7_2000_40 suffix=_hpf

    # visual comparison
    d.mon wx0
    d.rgb b=lsat7_2000_10 g=lsat7_2000_20 r=lsat7_2000_30

    # color balance pansharpened scene
    i.colors.enhance b=lsat7_2000_10_hpf g=lsat7_2000_20_hpf r=lsat7_2000_30_hpf
    d.rgb b=lsat7_2000_10_hpf g=lsat7_2000_20_hpf r=lsat7_2000_30_hpf

</div>

<div align="center" style="margin: 10px">

[<img src="i_fusion_hpf_lsat7_orig_rgb.png" data-border="0" width="600" height="379" alt="i.fusion.hpf example 1" />](i_fusion_hpf_lsat7_orig_rgb.png)  
*Figure: Original Landsat 7 RGB color composite at 28.5m resolution (North Carolina, Raleigh subset)*

</div>

<div align="center" style="margin: 10px">

[<img src="i_fusion_hpf_lsat7_hpf_rgb.png" data-border="0" width="600" height="379" alt="i.fusion.hpf example 2" />](i_fusion_hpf_lsat7_hpf_rgb.png)  
*Figure: Pansharpened Landsat 7 RGB color composite at 14.25m resolution(North Carolina, Raleigh subset)*

</div>

### <span id="further-examples">Further examples</span>

Various illustrated examples detailed in the document [i.fusion.hpf, implementation of the High Pass Filter Additive (HPFA) Image Fusion Technique](https://gitlab.com/NikosAlexandris/i.fusion.hpf/blob/master/Documentation.pdf) (PDF)

## <span id="todo">TODO</span>

- Go through [Submitting Python](https://trac.osgeo.org/grass/wiki/Submitting/Python)
- Access input raster by row I/O
- Support for parallel processing
- Proper command history tracking.
- Add timestamps (r.timestamp, temporal framework)
- Deduplicate code where applicable
- Make verbose level messages shorter, yet more informative (ie report center cell)
- Test if it compiles in other systems
- Check options to integrate in [i.pansharpen](https://grass.osgeo.org/grass-stable/manuals/i.pansharpen.html). Think of FFM methods vs. Others?
- Improve Documentation.lyx

## <span id="references">REFERENCES</span>

- Gangkofner, U. G., Pradhan, P. S., and Holcomb, D. W. (2008). Optimizing the high-pass filter addition technique for image fusion. PHOTOGRAMMETRIC ENGINEERING & REMOTE SENSING, 74(9):1107--1118.
- "ERDAS IMAGINE." Accessed March 19, 2015. [ERDAS IMAGINE Help](http://doc.hexagongeospatial.com/ERDAS%20IMAGINE/ERDAS_IMAGINE_Help/#ii_hpfmerge_mergedialog.htm).
- Aniruddha Ghosh & P.K. Joshi (2013) Assessment of pan-sharpened very high-resolution WorldView-2 images, International Journal of Remote Sensing, 34:23, 8336-8359

## <span id="see-also">SEE ALSO</span>

*[i.pansharpen](https://grass.osgeo.org/grass-stable/manuals/i.pansharpen.html)*

## <span id="authors">AUTHORS</span>

Nikos Alexandris  
Panagiotis Mavrogiorgos

## SOURCE CODE

Available at: [i.fusion.hpf source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.fusion.hpf) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.fusion.hpf))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
