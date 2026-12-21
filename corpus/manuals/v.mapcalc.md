<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.mapcalc*** - Vector map calculator.

## KEYWORDS

[vector](vector.html), [algebra](topic_algebra.html)

## SYNOPSIS

<div id="name">

**v.mapcalc**  

</div>

**v.mapcalc --help**  

<div id="synopsis">

**v.mapcalc** **expression**=*expression* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**expression**=*expression* **\[required\]**  
Expression to evaluate

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#program-use" class="toc">PROGRAM USE</a>
  - <a href="#operators-and-functions" class="toc">OPERATORS AND FUNCTIONS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.mapcalc* performs overlay and buffer functions on vector map layers. New vector map layers can be created which are expressions of existing vector map layers, boolean vector operations and buffer functions.

### <span id="program-use">PROGRAM USE</span>

The module expects its input as expression in the following form:  
  
**result = expression**  
  
This structure is similar to r.mapcalc, see *[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*. Where **result** is the name of a vector map layer that will contain the result of the calculation and **expression** is any valid combination of boolean and buffer operations for existing vector map layers.  
The input is given by using the first module option *expression=* . This option passes a **quoted** expression on the command line, for example:  

<div class="code">

    v.mapcalc expression="A = B"

</div>

Where **A** is the new vector map layer that will be equal to the existing vector map layer **B** in this case.  

<div class="code">

    v.mapcalc "A = B"

</div>

will give the same result.

### <span id="operators-and-functions">OPERATORS AND FUNCTIONS</span>

The module supports the following boolean vector operations:  

<div class="code">

     Boolean Name   Operator Meaning         Precedence   Correspondent function
    ----------------------------------------------------------------------------------
     AND            &        Intersection          1      (v.overlay operator=and)
     OR             |        Union                 1      (v.overlay operator=or)
     DISJOINT OR    +        Disjoint union        1      (v.patch)
     XOR            ^        Symmetric difference  1      (v.overlay operator=xor)
     NOT            ~        Complement            1      (v.overlay operator=not)

</div>

And vector functions:

<div class="code">

     buff_p(A, size)          Buffer the points of vector map layer A with size
     buff_l(A, size)          Buffer the lines of vector map layer A with size
     buff_a(A, size)          Buffer the areas of vector map layer A with size

</div>

## <span id="notes">NOTES</span>

As shown in the operator table above, the boolean vector operators do not have different precedence. In default setting the expression will be left associatively evaluated. To define specific precedence use parentheses around these expressions, for example:  

<div class="code">

     v.mapcalc expression="D = A & B | C"

</div>

Here the first intermediate result is the intersection of vector map layers **A & B**. This intermediate vector map layer is taken to create the union with vector map **C** to get the final result **D**. It represents the default behaviour of left associativity.

<div class="code">

     v.mapcalc expression="D = A & (B | C)"

</div>

Here the first intermediate result is taken from the parenthesized union of vector map layers **B \| C**. Afterwards the intersection of the intermediate vector map layer and **A** will be evaluated to get the final result vector map layer **D**.  
  
It should be noticed, that the order in which the operations are performed does matter. Different order of operations can lead to a different result.

## <span id="examples">EXAMPLES</span>

This example needed specific region setting. It should work in UTM and LL test locations.  
First set the regions extent and create two vector maps with one random points, respectively:

<div class="code">

    g.region s=0 n=30 w=0 e=50 b=0 t=50 res=10 res3=10 -p3

    v.random --o -z output=point_1 n=1 seed=1
    v.random --o -z output=point_2 n=1 seed=2
    v.info point_1
    v.info point_2

</div>

Then the vector algebra is used to create buffers around those points, cut out a subset and apply different boolean operation on the subsets in one statement:

<div class="code">

    v.mapcalc --o expr="buff_and = (buff_p(point_1, 30.0) ~ buff_p(point_1, 20.0)) & \
                        (buff_p(point_2, 35) ~ buff_p(point_2, 25))"
    v.mapcalc --o expr="buff_or  = (buff_p(point_1, 30.0) ~ buff_p(point_1, 20.0)) | \
                        (buff_p(point_2, 35) ~ buff_p(point_2, 25))"
    v.mapcalc --o expr="buff_xor = (buff_p(point_1, 30.0) ~ buff_p(point_1, 20.0)) ^ \
                        (buff_p(point_2, 35) ~ buff_p(point_2, 25))"
    v.mapcalc --o expr="buff_not = (buff_p(point_1, 30.0) ~ buff_p(point_1, 20.0)) ~ \
                        (buff_p(point_2, 35) ~ buff_p(point_2, 25))"

</div>

## <span id="references">REFERENCES</span>

The use of this module requires the following software to be installed: [PLY(Python-Lex-Yacc)](https://www.dabeaz.com/ply/)

<div class="code">

    # Ubuntu/Debian
    sudo apt-get install python-ply

    # Fedora
    sudo dnf install python-ply

</div>

## <span id="see-also">SEE ALSO</span>

*[v.overlay](https://grass.osgeo.org/grass-stable/manuals/v.overlay.html), [v.buffer](https://grass.osgeo.org/grass-stable/manuals/v.buffer.html), [v.patch](https://grass.osgeo.org/grass-stable/manuals/v.patch.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="authors">AUTHORS</span>

Thomas Leppelt, Soeren Gebbert, Thuenen Institut, Germany

## SOURCE CODE

Available at: [v.mapcalc source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.mapcalc) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.mapcalc))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
