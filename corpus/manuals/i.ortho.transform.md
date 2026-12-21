<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ortho.transform*** - Computes a coordinate transformation based on the control points.

## KEYWORDS

[imagery](imagery.html), [orthorectify](topic_orthorectify.html), [transformation](keywords.html#transformation), [GCP](keywords.html#GCP)

## SYNOPSIS

<div id="name">

**i.ortho.transform**  

</div>

**i.ortho.transform --help**  

<div id="synopsis">

**i.ortho.transform** \[-**srxp**\] **group**=*name* \[**format**=*string*\[,*string*,...\]\] \[**coords**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Display summary information

**-r**  
Reverse transform of coords file or coeff. dump

Target east,north,height coordinates to local x,y,z

**-x**  
Display transform matrix coefficients

**-p**  
Enable panorama camera correction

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

**group**=*name* **\[required\]**  
Name of input imagery group

**format**=*string\[,*string*,...\]*  
Output format

Options: *idx, src, dst, fwd, rev, fxy, rxy, fd, rd*

Default: *fd,rd*

**idx**: point index

**src**: source coordinates

**dst**: destination coordinates

**fwd**: forward coordinates (destination)

**rev**: reverse coordinates (source)

**fxy**: forward coordinates difference (destination)

**rxy**: reverse coordinates difference (source)

**fd**: forward error (destination)

**rd**: reverse error (source)

**coords**=*name*  
File containing coordinates to transform ("-" to read from stdin)

Local x,y,z coordinates to target east,north,height

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ortho.transform* is an utility to compute transformation based upon GCPs and output error measurements.

If coordinates are given with the **input** file option or fed from `stdin`, both the input and the output format is "x y z" with one coordinate pair per line. Reverse transform is performed with the **-r** flag.

The **format** option determines how control points are printed out. A summary on the control points can be printed with the **-s** flag. The summary includes maximum deviation observed when transforming GCPs and overall RMS. The **format** option is ignored when coordinates are given with the **input** file option.

## <span id="notes">NOTES</span>

Ortho-transformation is a 2-step transformation. First, source coordinates are transformed to sensor coordinates, then sensor coordinates are transformed to target coordinates.

## <span id="see-also">SEE ALSO</span>

*[i.rectify](i.rectify.html)*

## <span id="todo">TODO</span>

Update this document with x,y,z\<-\>E,N,H information

## <span id="authors">AUTHORS</span>

Brian J. Buckley  
Glynn Clements  
Hamish Bowman

## SOURCE CODE

Available at: [i.ortho.transform source code](https://github.com/OSGeo/grass/tree/main/imagery/i.ortho.photo/i.ortho.transform) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.ortho.photo/i.ortho.transform))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
