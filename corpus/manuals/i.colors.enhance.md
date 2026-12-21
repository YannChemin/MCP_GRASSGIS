<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.colors.enhance*** - Performs auto-balancing of colors for RGB images.

## KEYWORDS

[imagery](imagery.html), [RGB](topic_RGB.html), [satellite](keywords.html#satellite), [colors](keywords.html#colors)

## SYNOPSIS

<div id="name">

**i.colors.enhance**  

</div>

**i.colors.enhance --help**  

<div id="synopsis">

**i.colors.enhance** \[-**fprs**\] **red**=*name* **green**=*name* **blue**=*name* \[**strength**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Extend colors to full range of data on each channel

**-p**  
Preserve relative colors, adjust brightness only

**-r**  
Reset to standard color range

**-s**  
Process bands serially (default: run in parallel)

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

**red**=*name* **\[required\]**  
Name of red channel

**green**=*name* **\[required\]**  
Name of green channel

**blue**=*name* **\[required\]**  
Name of blue channel

**strength**=*float*  
Cropping intensity (upper brightness level)

Options: *0-100*

Default: *98*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.colors.enhance* auto-balances and enhances the color channels of a RGB image (e.g. from Landsat) to provide a more natural color mixture. Only the color table of each image band is modified, the base data remains untouched.

The module works by calculating a histogram for each color channel and removing an adjustable amount of outliers from either end before recalibrating the color scale with *r.colors*.

It will work with any 8-bit RGB imagery set and the script is easily modified to work with other datasets of greater band-depth.

## <span id="notes">NOTES</span>

Depending on the image, it may or may not be advantageous to use the **-p** flag to preserve the relative color scaling. You will have to experiment with the different options to find a setting that works best for your particular imagery.

The **strength** option should generally be set in the 90-99 range. The lower the number, the more saturated the image becomes. It represents the percentage cut-off for the top end of the color histogram curve. The lower end is fixed at 2% of the area under the curve.

For quicker execution of this module on large images you can achieve largely similar results by switching to a coarser resolution before the running of the module (using *g.region*) and then back to the original resolution afterwards.

## <span id="example">EXAMPLE</span>

North Carolina sample dataset example with Landsat data:

<div class="code">

    g.region raster=lsat7_2002_10 -p
    d.rgb blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30
    d.barscale at=55.3125,93.125 bcolor=white text_pos=over

    i.colors.enhance blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30 strength=95
    d.rgb blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30
    d.barscale at=55.3125,93.125 bcolor=white text_pos=over

</div>

![Uncorrected RGB composite of Landsat ETM channels B/G/R](i_colors_enhance_uncorrected.jpg)  
Uncorrected RGB composite of Landsat ETM channels B/G/R

![Color corrected RGB composite of Landsat ETM channels B/G/R](i_colors_enhance_corrected.jpg)  
Color corrected RGB composite of Landsat ETM channels B/G/R

## <span id="todo">TODO</span>

The **strength** option requires further refinement.

## <span id="see-also">SEE ALSO</span>

*[d.rgb](d.rgb.html), [g.region](g.region.html), [i.oif](i.oif.html), [r.colors](r.colors.html), [r.composite](r.composite.html), [r.univar](r.univar.html)*

## <span id="authors">AUTHORS</span>

Markus Neteler, Trento, Italy  
M. Hamish Bowman, Dept. Marine Science, Otago University, New Zealand

## SOURCE CODE

Available at: [i.colors.enhance source code](https://github.com/OSGeo/grass/tree/main/scripts/i.colors.enhance) ([history](https://github.com/OSGeo/grass/commits/main/scripts/i.colors.enhance))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
