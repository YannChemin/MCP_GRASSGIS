<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.northarrow*** - Displays a north arrow on the graphics monitor.

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html), [map annotations](keywords.html#map%20annotations), [arrow](keywords.html#arrow)

## SYNOPSIS

<div id="name">

**d.northarrow**  

</div>

**d.northarrow --help**  

<div id="synopsis">

**d.northarrow** \[-**twr**\] \[**style**=*string*\] \[**at**=*x,y*\] \[**rotation**=*float*\] \[**label**=*string*\] \[**color**=*name*\] \[**fill_color**=*name*\] \[**text_color**=*name*\] \[**width**=*float*\] \[**font**=*string*\] \[**fontsize**=*float*\] \[**path**=*name*\] \[**charset**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Draw the symbol without text

**-w**  
Do not rotate text with symbol

**-r**  
Use radians instead of degrees for rotation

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
North arrow style

Options: *1a, 1b, 2, 3, 4, 5, 6, 7a, 7b, 8a, 8b, 9, fancy_compass, basic_compass, arrow1, arrow2, arrow3, star*

Default: *1a*

**<img src="northarrows/1a.png" style="max-width: 80;" height="12" alt="1a" /> 1a**: Two color arrowhead

**<img src="northarrows/1b.png" style="max-width: 80;" height="12" alt="1b" /> 1b**: Two color arrowhead with circle

**<img src="northarrows/2.png" style="max-width: 80;" height="12" alt="2" /> 2**: Narrow with blending N

**<img src="northarrows/3.png" style="max-width: 80;" height="12" alt="3" /> 3**: Long with small arrowhead

**<img src="northarrows/4.png" style="max-width: 80;" height="12" alt="4" /> 4**: Inverted narrow inside a circle

**<img src="northarrows/5.png" style="max-width: 80;" height="12" alt="5" /> 5**: Triangle and N inside a circle

**<img src="northarrows/6.png" style="max-width: 80;" height="12" alt="6" /> 6**: Arrowhead and N inside a circle

**<img src="northarrows/7a.png" style="max-width: 80;" height="12" alt="7a" /> 7a**: Tall half convex arrowhead

**<img src="northarrows/7b.png" style="max-width: 80;" height="12" alt="7b" /> 7b**: Tall half concave arrowhead

**<img src="northarrows/8a.png" style="max-width: 80;" height="12" alt="8a" /> 8a**: Thin arrow in a circle

**<img src="northarrows/8b.png" style="max-width: 80;" height="12" alt="8b" /> 8b**: Fat arrow in a circle

**<img src="northarrows/9.png" style="max-width: 80;" height="12" alt="9" /> 9**: One color arrowhead

**<img src="northarrows/fancy_compass.png" style="max-width: 80;" height="12" alt="fancy_compass" /> fancy_compass**: Fancy compass

**<img src="northarrows/basic_compass.png" style="max-width: 80;" height="12" alt="basic_compass" /> basic_compass**: Basic compass

**<img src="northarrows/arrow1.png" style="max-width: 80;" height="12" alt="arrow1" /> arrow1**: Simple arrow

**<img src="northarrows/arrow2.png" style="max-width: 80;" height="12" alt="arrow2" /> arrow2**: Thin arrow

**<img src="northarrows/arrow3.png" style="max-width: 80;" height="12" alt="arrow3" /> arrow3**: Fat arrow

**<img src="northarrows/star.png" style="max-width: 80;" height="12" alt="star" /> star**: 4-point star

**at**=*x,y*  
Screen coordinates of the rectangle's top-left corner

(0,0) is lower-left of the display frame

Options: *0-100*

Default: *85.0,15.0*

**rotation**=*float*  
Rotation angle in degrees (counter-clockwise)

Default: *0*

**label**=*string*  
Displayed letter on the top of arrow

Default: *N*

**color**=*name*  
Line color

Either a standard color name, R:G:B triplet, or "none"

Default: *black*

**fill_color**=*name*  
Fill color

Either a standard color name, R:G:B triplet, or "none"

Default: *black*

**text_color**=*name*  
Text color

Either a standard color name or R:G:B triplet

**width**=*float*  
Line width

Default: *0*

**font**=*string*  
Font name

**fontsize**=*float*  
Font size

Options: *1-360*

Default: *14*

**path**=*name*  
Path to font file

**charset**=*string*  
Text encoding (only applicable to TrueType fonts)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.northarrow* displays a north arrow symbol at the given screen coordinates. If no coordinates are given it will draw the north arrow in the bottom right of the display. It can draw the north arrow in a number of styles (see the [wiki page](https://grasswiki.osgeo.org/wiki/Cartography#Display_monitors) for details). With certain styles of north arrow label 'N' is displayed by default, and can be changed with option **label**, for example for different languages. The label can be hidden with **-t** flag.

North arrow can be rotated, for example to align with true north, not grid north. The angle in degrees counter-clockwise (or radians with **-r** flag) can be specified with option **rotation**. Label is rotated together with the arrow, unless flag **-w** is specified.

## <span id="examples">EXAMPLES</span>

Display a north arrow symbol as a basic compas with label NORTH, rotated by 8 degrees with label, with black line and gray fill:  

<div class="code">

    d.mon wx0
    d.northarrow style=basic_compas rotation=8 label=NORTH -w color=black fill_color=gray
    d.mon -r

</div>

## <span id="see-also">SEE ALSO</span>

*[d.barscale](d.barscale.html), [d.graph](d.graph.html), [d.grid](d.grid.html), [d.legend](d.legend.html)*

## <span id="authors">AUTHORS</span>

Hamish Bowman, *Department of Geology, University of Otago, New Zealand*  
Improvements as part of GSoC 2016 by Adam Laza, *CTU in Prague*

## SOURCE CODE

Available at: [d.northarrow source code](https://github.com/OSGeo/grass/tree/main/display/d.northarrow) ([history](https://github.com/OSGeo/grass/commits/main/display/d.northarrow))

Latest change: Wednesday Dec 02 09:24:47 2026 in commit: 39d53001a4f5952811d39fdfcecd5923395903c9

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
