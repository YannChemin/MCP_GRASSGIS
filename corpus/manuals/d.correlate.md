<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.correlate*** - Prints a graph of the correlation between raster maps (in pairs).

## KEYWORDS

[display](display.html), [statistics](topic_statistics.html), [raster](keywords.html#raster), [diagram](keywords.html#diagram), [correlation](keywords.html#correlation)

## SYNOPSIS

<div id="name">

**d.correlate**  

</div>

**d.correlate --help**  

<div id="synopsis">

**d.correlate** **map**=*name*\[,*name*,...\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**map**=*name\[,*name*,...\]* **\[required\]**  
Name of raster map(s)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.correlate* displays graphically the results of a *r.stats* analysis run on two raster map layers. This module highlights the correlation (or lack of it) among data layers (scattergram).

The results are displayed in the active display frame on the user's graphics monitor. *d.correlate* erases the active frame before displaying results. If no graphics monitor is open, a file `map.png` is generated in the current directory.

## <span id="notes">NOTES</span>

If three or four map layers are specified, the correlation among each combination of two data layers is displayed.

## <span id="example">EXAMPLE</span>

Scatterplot of two LANDSAT TM7 channels (North Carolina sample dataset):

<div class="code">

    g.region raster=lsat7_2002_30 -p
    d.correlate map=lsat7_2002_30,lsat7_2002_40

</div>

<img src="d_correlate_plot.png" data-border="1" alt="Scatterplot of two LANDSAT TM7 channels" />  
Scatterplot of two LANDSAT TM7 channels

## <span id="see-also">SEE ALSO</span>

*[d.text](d.text.html), [d.graph](d.graph.html), [r.coin](r.coin.html), [r.regression.line](r.regression.line.html), [r.stats](r.stats.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, [U.S.Army Construction Engineering Research Laboratory](http://www.cecer.army.mil/)

Rewritten to GRASS 6 (from csh to sh) by Markus Neteler; from sh to Python by Glynn Clements

## SOURCE CODE

Available at: [d.correlate source code](https://github.com/OSGeo/grass/tree/main/scripts/d.correlate) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.correlate))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
