<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.what.color*** - Queries colors for a raster map layer.

## KEYWORDS

[raster](raster.html), [querying](topic_querying.html), [color table](keywords.html#color%20table)

## SYNOPSIS

<div id="name">

**r.what.color**  

</div>

**r.what.color --help**  

<div id="synopsis">

**r.what.color** \[-**i**\] **input**=*name* \[**value**=*float*\[,*float*,...\]\] \[**format**=*string*\] **color_format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Read values from stdin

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

**value**=*float\[,*float*,...\]*  
Values to query colors for

**format**=*string*  
Output format ('plain', 'json', or printf-style string)

Output format printf-style is deprecated, use 'color_format' option instead.

Default: *%d:%d:%d*

**color_format**=*name* **\[required\]**  
Color format

Color format for output values. Applies only when format is set to 'plain' or 'json'.

Options: *rgb, hex, hsv, triplet*

Default: *hex*

**rgb**: output color in RGB format

**hex**: output color in HEX format

**hsv**: output color in HSV format (experimental)

**triplet**: output color in colon-separated RGB format

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.what.color* outputs the color associated with user-specified category values in a raster input map.

Values may be specified either using the **values=** option, or by specifying the **-i** flag and passing the values on `stdin`, one per line.

For each value which is specified, a line of output will be generated consisting of the category value followed by the color, e.g.:

<div class="code">

    r.what.color input=elevation.dem value=1500
    1500: 223:127:31

</div>

If the input map is an integer (CELL) map, the category will be written as an integer (no decimal point), otherwise it will be written in floating point format (*printf("%.15g")* format).

If the lookup fails for a value, the color will be output as an asterisk, e.g.:

<div class="code">

    r.what.color input=elevation.dem value=9999
    9999: *

</div>

If a value cannot be parsed, both the value and the color will be output as an asterisk, e.g.:

<div class="code">

    r.what.color input=elevation.dem value=bogus
    *: *

</div>

The format can be changed using the **format=** option. The value should be a *printf()*-style format string containing three conversion specifiers for the red, green and blue values respectively, e.g.:

<div class="code">

    r.what.color input=elevation.dem value=1500 format='%02x:%02x:%02x'
    1500: df:7f:1f

</div>

If your system supports the *%m\$* syntax, you can change the ordering of the components, e.g.:

<div class="code">

    r.what.color input=elevation.dem value=1500 format='%3$02x:%2$02x:%1$02x'
    1500: 1f:7f:df

</div>

Common formats:  

- Tcl/Tk: `format="#%02x%02x%02x"`
- WxPython: `format='"#%02x%02x%02x"'` or `format='"(%d,%d,%d)"'`

## <span id="see-also">SEE ALSO</span>

*[r.what](r.what.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.what.color source code](https://github.com/OSGeo/grass/tree/main/raster/r.what.color) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.what.color))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
