<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.transform*** - Computes a coordinate transformation based on the control points.

## KEYWORDS

[miscellaneous](miscellaneous.html), [transformation](topic_transformation.html), [GCP](keywords.html#GCP)

## SYNOPSIS

<div id="name">

**m.transform**  

</div>

**m.transform --help**  

<div id="synopsis">

**m.transform** \[-**srx**\] **group**=*name* **order**=*integer* \[**format**=*string*\[,*string*,...\]\] \[**input**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Display summary information

**-r**  
Reverse transform of coords file or coeff. dump

Target east,north coordinates to local x,y

**-x**  
Display transform matrix coefficients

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

**order**=*integer* **\[required\]**  
Rectification polynomial order

Options: *1-3*

Default: *1*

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

**input**=*name*  
File containing coordinates to transform ("-" to read from stdin)

Local x,y coordinates to target east,north

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*m.transform* is an utility to compute transformation based upon GCPs and output error measurements.

If coordinates are given with the **input** file option or fed from `stdin`, both the input and the output format is "x y" with one coordinate pair per line. Reverse transform is performed with the **-r** flag.

The **format** option determines how control points are printed out. A summary on the control points can be printed with the **-s** flag. The summary includes maximum deviation observed when transforming GCPs and overall RMS. The **format** option is ignored when coordinates are given with the **input** file option.

## <span id="notes">NOTES</span>

The transformations are:

order=1:

<div class="code">

        e = [E0 E1][1]·[1]
            [E2  0][e] [n]

        n = [N0 N1][1]·[1]
            [N2  0][e] [n]

</div>

order=2:

<div class="code">

        e = [E0 E1 E3][1 ] [1 ]
            [E2 E4  0][e ]·[n ]
            [E5  0  0][e²] [n²]

        n = [N0 N1 N3][1 ] [1 ]
            [N2 N4  0][e ]·[n ]
            [N5  0  0][e²] [n²]

</div>

order=3:

<div class="code">

        e = [E0 E1 E3 E6][1 ] [1 ]
            [E2 E4 E7  0][e ]·[n ]
            [E5 E8  0  0][e²] [n²]
            [E9  0  0  0][e³] [n³]

        n = [N0 N1 N3 N6][1 ] [1 ]
            [N2 N4 N7  0][e ]·[n ]
            [N5 N8  0  0][e²] [n²]
            [N9  0  0  0][e³] [n³]

</div>

\["·" = dot-product, (AE)·N = N'EA\]

In other words, *order=1* and *order=2* are equivalent to *order=3* with the higher coefficients equal to zero.

## <span id="see-also">SEE ALSO</span>

*[i.ortho.transform](i.ortho.transform.html), [i.rectify](i.rectify.html), [v.rectify](v.rectify.html), [v.transform](v.transform.html)*

## <span id="authors">AUTHORS</span>

Brian J. Buckley  
Glynn Clements  
Hamish Bowman

## SOURCE CODE

Available at: [m.transform source code](https://github.com/OSGeo/grass/tree/main/misc/m.transform) ([history](https://github.com/OSGeo/grass/commits/main/misc/m.transform))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
