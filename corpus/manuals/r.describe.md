<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.describe*** - Prints terse list of category values found in a raster map layer.

## KEYWORDS

[raster](raster.html), [metadata](topic_metadata.html)

## SYNOPSIS

<div id="name">

**r.describe**  

</div>

**r.describe --help**  

<div id="synopsis">

**r.describe** \[-**1rndi**\] **map**=*name* \[**null_value**=*string*\] \[**nsteps**=*integer*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-1**  
Print the output one value per line

**-r**  
Only print the range of the data

**-n**  
Suppress reporting of any NULLs

**-d**  
Use the current region

**-i**  
Read floating-point map as integer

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

**null_value**=*string*  
String representing NULL value

Default: *\**

**nsteps**=*integer*  
Number of quantization steps

Default: *255*

**format**=*name* **\[required\]**  
Output format

Options: *plain, json*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#flags" class="toc">FLAGS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#print-the-full-list-of-raster-map-categories" class="toc">Print the full list of raster map categories</a>
  - <a href="#print-the-raster-range-only" class="toc">Print the raster range only</a>
  - <a href="#print-raster-map-category-range,-suppressing-nulls" class="toc">Print raster map category range, suppressing nulls</a>
  - <a href="#print-raster-map-categories,-one-category-per-line" class="toc">Print raster map categories, one category per line</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.describe*** prints a terse listing of category values found in a user-specified raster map layer.

***r.describe*** ignores the current geographic region and mask, and reads the full extent of the input raster map. This functionality is useful if the user intends to *reclassify* or *rescale* the data, since these functions (*[r.reclass](r.reclass.html)* and *[r.rescale](r.rescale.html)*) also ignore the current *geographic region* and *mask*.

The ***nv*** parameter sets the string to be used to represent `NULL` values in the module output; the default is '\*'.

The ***nsteps*** parameter sets the number of quantisation steps to divide into the input raster map.

## <span id="notes">NOTES</span>

### <span id="flags">FLAGS</span>

If the user selects the **-r** flag, a range of category values found in the raster map layer will be printed. The range is divided into three groups: negative, positive, and zero. If negative values occur, the minimum and maximum negative values will be printed. If positive values occur, the minimum and maximum positive values will be printed. If zero occurs, this will be indicated. The range report will generally run faster than the full list (the default output).

The **-d** flag can be used to force *r.describe* to respect the current region extents when reporting raster map categories. The default behavior is to read the full extent of the input raster map.

If the **-1** flag is specified, the output appears with one category value/range per line.

The **-n** flag suppresses the reporting of `NULL` values.

## <span id="examples">EXAMPLES</span>

The following examples are from the Spearfish60 sample dataset:

### <span id="print-the-full-list-of-raster-map-categories">Print the full list of raster map categories</span>

<div class="code">

    r.describe landcover.30m
    * 11 21-23 31 32 41-43 51 71 81-83 85 91 92

</div>

### <span id="print-the-raster-range-only">Print the raster range only</span>

<div class="code">

    r.describe -r landcover.30m
    11 thru 92
    *

</div>

### <span id="print-raster-map-category-range,-suppressing-nulls">Print raster map category range, suppressing nulls</span>

<div class="code">

    r.describe -n landcover.30m
    11 21-23 31 32 41-43 51 71 81-83 85 91 92

</div>

### <span id="print-raster-map-categories,-one-category-per-line">Print raster map categories, one category per line</span>

<div class="code">

    r.describe -1 geology

    *
    1
    2
    3
    4
    5
    6
    7
    8
    9

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.mask](r.mask.html), [r.reclass](r.reclass.html), [r.report](r.report.html), [r.rescale](r.rescale.html), [r.stats](r.stats.html), [r.univar](r.univar.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.describe source code](https://github.com/OSGeo/grass/tree/main/raster/r.describe) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.describe))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
