<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.barscale*** - Displays a barscale on the graphics monitor.

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html)

## SYNOPSIS

<div id="name">

**d.barscale**  

</div>

**d.barscale --help**  

<div id="synopsis">

**d.barscale** \[-**ftn**\] \[**style**=*string*\] \[**at**=*x,y*\] \[**length**=*integer*\] \[**units**=*string*\] \[**label**=*string*\] \[**segment**=*integer*\] \[**color**=*name*\] \[**bgcolor**=*name*\] \[**text_position**=*string*\] \[**width_scale**=*float*\] \[**font**=*string*\] \[**fontsize**=*float*\] \[**path**=*name*\] \[**charset**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Use feet/miles instead of meters

**-t**  
Draw the scale bar without text

**-n**  
Display north-arrow symbol.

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

**style**=*string*  
Type of barscale to draw

Options: *classic, line, solid, hollow, full_checker, part_checker, mixed_checker, tail_checker, up_ticks, down_ticks, both_ticks, arrow_ends*

Default: *classic*

**<img src="barscales/classic.png" style="max-width: 80;" height="12" alt="classic" /> classic**: Classic style

**<img src="barscales/line.png" style="max-width: 80;" height="12" alt="line" /> line**: Line style

**<img src="barscales/solid.png" style="max-width: 80;" height="12" alt="solid" /> solid**: Solid style

**<img src="barscales/hollow.png" style="max-width: 80;" height="12" alt="hollow" /> hollow**: Hollow style

**<img src="barscales/full_checker.png" style="max-width: 80;" height="12" alt="full_checker" /> full_checker**: Full checker style

**<img src="barscales/part_checker.png" style="max-width: 80;" height="12" alt="part_checker" /> part_checker**: Part checker style

**<img src="barscales/mixed_checker.png" style="max-width: 80;" height="12" alt="mixed_checker" /> mixed_checker**: Mixed checker style

**<img src="barscales/tail_checker.png" style="max-width: 80;" height="12" alt="tail_checker" /> tail_checker**: Tail checker style

**<img src="barscales/up_ticks.png" style="max-width: 80;" height="12" alt="up_ticks" /> up_ticks**: Up ticks style

**<img src="barscales/down_ticks.png" style="max-width: 80;" height="12" alt="down_ticks" /> down_ticks**: Down ticks style

**<img src="barscales/both_ticks.png" style="max-width: 80;" height="12" alt="both_ticks" /> both_ticks**: Both ticks style

**<img src="barscales/arrow_ends.png" style="max-width: 80;" height="12" alt="arrow_ends" /> arrow_ends**: Arrow ends style

**at**=*x,y*  
Screen coordinates of the rectangle's top-left corner

(0,0) is lower-left of the display frame

Options: *0-100*

Default: *0.0,10.0*

**length**=*integer*  
Length of barscale in units set by the units option

Map units if units is not given; 0 picks a length automatically

Options: *0-*

Default: *0*

**units**=*string*  
Barscale units to display

Options: *meters, kilometers, feet, miles*

**label**=*string*  
Custom label of unit

**segment**=*integer*  
Number of segments

Options: *1-100*

Default: *10*

**color**=*name*  
Bar scale and text color

Either a standard color name or R:G:B triplet

Default: *black*

**bgcolor**=*name*  
Background color (drawn behind the bar)

Either a standard color name, R:G:B triplet, or "none"

Default: *white*

**text_position**=*string*  
Text position

Options: *under, over, left, right*

Default: *right*

**width_scale**=*float*  
Scale factor to change bar width

Options: *0.5-100*

Default: *1*

**font**=*string*  
Font name

**fontsize**=*float*  
Font size

Options: *1-360*

Default: *12*

**path**=*name*  
Path to font file

**charset**=*string*  
Text encoding (only applicable to TrueType fonts)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.barscale* displays a barscale on the graphics monitor at the given screen coordinates. If no coordinates are given it will draw the barscale in the bottom left of the display.

The barscale can drawn in a number of styles (see **style** parameter for their previews).

## <span id="note">NOTE</span>

*d.barscale* will not work with Lat/Lon coordinate reference system as the horizontal scale distance changes with latitude. Try *[d.grid](d.grid.html)* instead.

## <span id="see-also">SEE ALSO</span>

*[d.graph](d.graph.html), [d.grid](d.grid.html), [d.legend](d.legend.html), [d.northarrow](d.northarrow.html), [g.region](g.region.html)*

## <span id="authors">AUTHORS</span>

Unknown, from USACE/CERL.  
Major rewrite for GRASS 7 by Hamish Bowman

## SOURCE CODE

Available at: [d.barscale source code](https://github.com/OSGeo/grass/tree/main/display/d.barscale) ([history](https://github.com/OSGeo/grass/commits/main/display/d.barscale))

Latest change: Wednesday Dec 02 09:24:47 2026 in commit: 39d53001a4f5952811d39fdfcecd5923395903c9

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
