<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.stddev*** - Sets color rules based on stddev from a raster map's mean value.

## KEYWORDS

[raster](raster.html), [color table](topic_color_table.html)

## SYNOPSIS

<div id="name">

**r.colors.stddev**  

</div>

**r.colors.stddev --help**  

<div id="synopsis">

**r.colors.stddev** \[-**bz**\] **map**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Color using standard deviation bands

**-z**  
Force center at zero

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

**map**=*name* **\[required\]**  
Name of raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.colors.stddev* set raster map color rules based on standard deviations from a map's mean value, either as a continuous color gradient or in color bands per standard deviation (S.D.) from the mean.

With the color band option values less that 1 S.D. from the mean are colored green, within 1-2 S.D. are colored yellow, within 2-3 S.D. are colored red, and beyond 3 S.D. are colored black.

For a differences map there is an option to lock the center of the color table at zero. Values more than two S.D. below the mean will be colored blue; values below the mean but less than 2 S.D. away will transition to white, and above the mean the colors will similarly transition to full red at +2 S.D.

## <span id="example">EXAMPLE</span>

North Carolina sample dataset:

<div class="code">

    g.region raster=elevation -p
    r.colors.stddev elevation

</div>

<div align="center" style="margin: 10px">

[<img src="r_colors_stddev.png" data-border="0" width="600" height="540" alt="r.colors.stddev example" />](r_colors_stddev.png)  
*Figure: Standard deviations from mean elevation*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.colors](r.colors.html), [r.univar](r.univar.html), [v.colors](v.colors.html)*

## <span id="author">AUTHOR</span>

Hamish Bowman, *Dunedin, New Zealand*

## SOURCE CODE

Available at: [r.colors.stddev source code](https://github.com/OSGeo/grass/tree/main/scripts/r.colors.stddev) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.colors.stddev))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
