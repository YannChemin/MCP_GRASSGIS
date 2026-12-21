<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.quant*** - Produces the quantization file for a floating-point map.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [quantization](keywords.html#quantization)

## SYNOPSIS

<div id="name">

**r.quant**  

</div>

**r.quant --help**  

<div id="synopsis">

**r.quant** \[-**tr**\] **input**=*string*\[,*string*,...\] \[**rules**=*name*\] \[**basemap**=*string*\] \[**fprange**=*dmin,dmax*\] \[**range**=*min,max*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Truncate floating point data

**-r**  
Round floating point data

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

**input**=*string\[,*string*,...\]* **\[required\]**  
Raster map(s) to be quantized

**rules**=*name*  
Path to rules file ("-" to read from stdin)

**basemap**=*string*  
Base map to take quant rules from

**fprange**=*dmin,dmax*  
Floating point range: dmin,dmax

**range**=*min,max*  
Integer range: min,max

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#quant-rules" class="toc">Quant rules</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.quant* produces the quantization file for a floating-point map.

The *map* parameter defines the map for which the rules are to be created. If more than one map is specified, then this implies that the floating-point range is the minimum and maximum of all the maps together, unless either *basemap=map* or *fprange=min,max* is specified.

### <span id="quant-rules">Quant rules</span>

The quant rules have to be entered interactively.

If rules is specified, the input has the form:

<div class="code">

    value1:value2:cat1:[cat2]

</div>

where *value1* and *value2* are floating point values and *cat1* and *cat2* are integers. If *cat2* is missing, it is taken to be equal to *cat1*. All values can be *"\*"* which means infinity.

## <span id="note">NOTE</span>

It is an error to specify both *basemap* and *fprange*.

## <span id="see-also">SEE ALSO</span>

*[r.support](r.support.html), [r.null](r.null.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, Olga Waupotitsch, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.quant source code](https://github.com/OSGeo/grass/tree/main/raster/r.quant) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.quant))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
