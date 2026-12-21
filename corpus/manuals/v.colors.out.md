<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.colors.out*** - Exports the color table associated with a vector map.

## KEYWORDS

[vector](vector.html), [color table](topic_color_table.html), [export](keywords.html#export)

## SYNOPSIS

<div id="name">

**v.colors.out**  

</div>

**v.colors.out --help**  

<div id="synopsis">

**v.colors.out** \[-**p**\] **map**=*name* \[**layer**=*string*\] \[**rules**=*name*\] \[**column**=*name*\] **format**=*name* **color_format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**rules**=*name*  
Path to output rules file

If not given write to standard output

**column**=*name*  
Name of attribute (numeric) column to which refer color rules

If not given, color rules refer to categories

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

*v.colors.out* allows the user to export the color table for a vector map to a file which is suitable as input to *[v.colors](v.colors.html)*.

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.colors.out map=soils_general rules=rules.txt
    v.colors map=soils_wake rules=rules.txt

</div>

## <span id="see-also">SEE ALSO</span>

*[v.colors](v.colors.html), [r.colors](r.colors.html), [r3.colors](r3.colors.html), [r.colors.out](r.colors.out.html), [r3.colors.out](r3.colors.out.html)*

## <span id="author">AUTHOR</span>

Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.colors.out source code](https://github.com/OSGeo/grass/tree/main/vector/v.colors.out) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.colors.out))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
