<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.out*** - Exports the color table associated with a raster map.

## KEYWORDS

[raster](raster.html), [color table](topic_color_table.html), [export](keywords.html#export)

## SYNOPSIS

<div id="name">

**r.colors.out**  

</div>

**r.colors.out --help**  

<div id="synopsis">

**r.colors.out** \[-**p**\] **map**=*name* \[**rules**=*name*\] **format**=*name* **color_format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Output values as percentages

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

**map**=*name* **\[required\]**  
Name of raster map

**rules**=*name*  
Path to output rules file

If not given write to standard output

**format**=*name* **\[required\]**  
Output format

Options: *plain, json*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

**color_format**=*name* **\[required\]**  
Color format

Color format for output values.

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
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.colors.out* allows the user to export the color table for a raster map to a file which is suitable as input to *[r.colors](r.colors.html)*.

## <span id="examples">EXAMPLES</span>

<div class="code">

    r.colors.out map=el_D782_6m rules=rules.txt
    r.colors map=el_D783_6m rules=rules.txt
    r.colors.out map=el_D782_6m rules=rules.json format=json

</div>

## <span id="see-also">SEE ALSO</span>

*[r.colors](r.colors.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.colors.out source code](https://github.com/OSGeo/grass/tree/main/raster/r.colors.out) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.colors.out))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
