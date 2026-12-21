<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mapcalc*** - Raster map calculator.

## KEYWORDS

[raster](raster.html), [algebra](topic_algebra.html)

## SYNOPSIS

<div id="name">

**r.mapcalc**  

</div>

**r.mapcalc --help**  

<div id="synopsis">

**r.mapcalc** \[-**sl**\] \[**expression**=*string*\] \[**region**=*string*\] \[**file**=*name*\] \[**seed**=*integer*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Generate random seed (result is non-deterministic) \[deprecated\]

This flag is deprecated and will be removed in a future release. Seeding is automatic or use parameter seed.

**-l**  
List input and output maps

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

**expression**=*string*  
Expression to evaluate

**region**=*string*  
The computational region that should be used.

Options: *current, intersect, union*

Default: *current*

**current**: current uses the current region of the mapset

**intersect**: intersect computes the intersection region between all input maps and uses the smallest resolution

**union**: union computes the union extent of all map regions and uses the smallest resolution

**file**=*name*  
File containing expression(s) to evaluate

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#program-use" class="toc">Program use</a>
  - <a href="#computational-regions-in-r.mapcalc" class="toc">Computational regions in r.mapcalc</a>
  - <a href="#operators-and-order-of-precedence" class="toc">Operators and order of precedence</a>
  - <a href="#raster-map-layer-names" class="toc">Raster map layer names</a>
  - <a href="#the-neighborhood-modifier" class="toc">The neighborhood modifier</a>
  - <a href="#raster-map-layer-values-from-the-category-file" class="toc">Raster map layer values from the category file</a>
  - <a href="#grey-scale-equivalents-and-color-separates" class="toc">Grey scale equivalents and color separates</a>
  - <a href="#functions" class="toc">Functions</a>
  - <a href="#data-types-and-their-precision" class="toc">Data types and their precision</a>
  - <a href="#floating-point-values-in-the-expression" class="toc">Floating point values in the expression</a>
  - <a href="#null-support" class="toc">NULL support</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#usage-from-command-line" class="toc">Usage from command line</a>
  - <a href="#multiple-computations" class="toc">Multiple computations</a>
  - <a href="#backwards-compatibility" class="toc">Backwards compatibility</a>
  - <a href="#interactive-input-in-command-line" class="toc">Interactive input in command line</a>
  - <a href="#raster-mask-handling" class="toc">Raster mask handling</a>
  - <a href="#eval-function" class="toc">eval function</a>
  - <a href="#using-the-same-map-for-input-and-output-results" class="toc">Using the same map for input and output results</a>
  - <a href="#random-number-generator-initialization" class="toc">Random number generator initialization</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mapcalc* performs arithmetic on raster map layers. New raster map layers can be created which are arithmetic expressions involving existing raster map layers, integer or floating point constants, and functions.

### <span id="program-use">Program use</span>

*r.mapcalc* expression have the form:

**result =** *expression*

where *result* is the name of a raster map layer to contain the result of the calculation and **expression** is any legal arithmetic expression involving existing raster map layers (except *result* itself), integer or floating point constants, and functions known to the calculator. Parentheses are allowed in the expression and may be nested to any depth. *result* will be created in the user's current mapset.

As **expression=** is the first option, it is the default. This means that passing an expression on the command line is possible as long as the expression is quoted and a space is included before the first *=* sign. Example ('foo' is the resulting map):

<div class="code">

    r.mapcalc "foo = 1"

</div>

or:

<div class="code">

    r.mapcalc 'foo = 1'

</div>

An unquoted expression (i.e. split over multiple arguments) won't work, nor will omitting the space before the = sign:

<div class="code">

    r.mapcalc 'foo=1'
    Sorry, <foo> is not a valid parameter

</div>

To read command from the file, use file= explicitly, e.g.:

<div class="code">

    r.mapcalc file=file

</div>

or:

<div class="code">

    r.mapcalc file=- < file

</div>

or:

<div class="code">

    r.mapcalc file=- <<EOF
    foo = 1
    EOF

</div>

The formula entered to *r.mapcalc* by the user is recorded both in the *result* map title (which appears in the category file for *result*) and in the history file for *result*.

Some characters have special meaning to the command shell. If the user is entering input to *r.mapcalc* on the command line, expressions should be enclosed within single quotes. See NOTES, below.

### <span id="computational-regions-in-r.mapcalc">Computational regions in r.mapcalc</span>

By default *r.mapcalc* uses the current region as computational region that was set with [g.region](g.region.html) for processing. Sometimes it is necessary to use a region that is derived from the raster maps in the expression to set the computational region. This is of high importance for modules that use r.mapcalc internally to process time series of satellite images that all have different spatial extents. A module that requires this feature is [t.rast.algebra](t.rast.algebra.html). The *region* option of *r.mapcalc* was implemented to address this requirement. It allows computing and using a region based on all raster maps in an expression. Three modes are supported:

- Setting the *region* parameter to *current* will result in the use of the current region as computational region. This is the default. The current region can be set with [g.region](g.region.html).
- The parameter *union* will force r.mapcalc to compute the disjoint union of all regions from raster maps specified in the expression. This computed region will then be used as computational region at runtime. The region of the mapset will not be modified. The smallest spatial resolution of all raster maps will be used for processing.
- The parameter *intersect* will force r.mapcalc to compute the intersection of all regions from raster maps specified in the expression. This computed region will then be used as computational region at runtime. The region of the mapset will not be modified. The smallest spatial resolution of all raster maps will be used for processing.

### <span id="operators-and-order-of-precedence">Operators and order of precedence</span>

The following operators are supported:

<div class="code">

         Operator   Meaning                    Type        Precedence
         --------------------------------------------------------------
         -          negation                   Arithmetic  12
         ~          one's complement           Bitwise     12
         !          not                        Logical     12
         ^          exponentiation             Arithmetic  11
         %          modulus                    Arithmetic  10
         /          division                   Arithmetic  10
         *          multiplication             Arithmetic  10
         +          addition                   Arithmetic   9
         -          subtraction                Arithmetic   9
         <<         left shift                 Bitwise      8
         >>         right shift                Bitwise      8
         >>>        right shift (unsigned)     Bitwise      8
         >          greater than               Logical      7
         >=         greater than or equal      Logical      7
         <          less than                  Logical      7
         <=         less than or equal         Logical      7
         ==         equal                      Logical      6
         !=         not equal                  Logical      6
         &          bitwise and                Bitwise      5
         |          bitwise or                 Bitwise      4
         &&         logical and                Logical      3
         &&&        logical and[1]             Logical      3
         ||         logical or                 Logical      2
         |||        logical or[1]              Logical      2
         ?:         conditional                Logical      1

</div>

(modulus is the remainder upon division)

\[1\] The &&& and \|\|\| operators handle null values differently to other operators. See the section entitled **NULL support** below for more details.

The operators are applied from left to right, with those of higher precedence applied before those with lower precedence. Division by 0 and modulus by 0 are acceptable and give a NULL result. The logical operators give a 1 result if the comparison is true, 0 otherwise.

### <span id="raster-map-layer-names">Raster map layer names</span>

Anything in the expression which is not a number, operator, or function name is taken to be a raster map layer name. Examples:

<div class="code">

    elevation
    x3
    3d.his

</div>

Most GRASS raster map layers meet this naming convention. However, if a raster map layer has a name which conflicts with the above rule, it should be quoted. For example, the expression

<div class="code">

    x = a-b

</div>

would be interpreted as: x equals a minus b, whereas

<div class="code">

    x = "a-b"

</div>

would be interpreted as: x equals the raster map layer named *a-b*

Also

<div class="code">

    x = 3107

</div>

would create *x* filled with the number 3107, while

<div class="code">

    x = "3107"

</div>

would copy the raster map layer *3107* to the raster map layer *x*.

Quotes are not required unless the raster map layer names look like numbers or contain operators, OR unless the program is run non-interactively. Examples given here assume the program is run interactively. See NOTES, below.

*r.mapcalc* will look for the raster map layers according to the user's current mapset search path. It is possible to override the search path and specify the mapset from which to select the raster map layer. This is done by specifying the raster map layer name in the form:

<div class="code">

    name@mapset

</div>

For example, the following is a legal expression:

<div class="code">

    result = x@PERMANENT / y@SOILS

</div>

The mapset specified does not have to be in the mapset search path. (This method of overriding the mapset search path is common to all GRASS commands, not just *r.mapcalc*.)

### <span id="the-neighborhood-modifier">The neighborhood modifier</span>

Maps and images are data base files stored in raster format, i.e., two-dimensional matrices of integer values. In *r.mapcalc*, maps may be followed by a *neighborhood* modifier that specifies a relative offset from the current cell being evaluated. The format is *map\[r,c\]*, where *r* is the row offset and *c* is the column offset. For example, *map\[1,2\]* refers to the cell one row below and two columns to the right of the current cell, *map\[-2,-1\]* refers to the cell two rows above and one column to the left of the current cell, and *map\[0,1\]* refers to the cell one column to the right of the current cell. This syntax permits the development of neighborhood-type filters within a single map or across multiple maps.

The neighborhood modifier cannot be used on maps generated within same *r.mapcalc* command run (see "KNOWN ISSUES" section).

### <span id="raster-map-layer-values-from-the-category-file">Raster map layer values from the category file</span>

Sometimes it is desirable to use a value associated with a category's *label* instead of the category value itself. If a raster map layer name is preceded by the **@** operator, then the labels in the category file for the raster map layer are used in the expression instead of the category value.

For example, suppose that the raster map layer *soil.ph* (representing soil pH values) has a category file with labels as follows:

<div class="code">

    cat     label
    ------------------
    0       no data
    1       1.4
    2       2.4
    3       3.5
    4       5.8
    5       7.2
    6       8.8
    7       9.4

</div>

Then the expression:

<div class="code">

    result = @soils.ph

</div>

would produce a result with category values 0, 1.4, 2.4, 3.5, 5.8, 7.2, 8.8 and 9.4.

Note that this operator may only be applied to raster map layers and produces a floating point value in the expression. Therefore, the category label must start with a valid number. If the category label is integer, it will be represented by a floating point number. I the category label does not start with a number or is missing, it will be represented by NULL (no data) in the resulting raster map.

### <span id="grey-scale-equivalents-and-color-separates">Grey scale equivalents and color separates</span>

It is often helpful to manipulate the colors assigned to map categories. This is particularly useful when the spectral properties of cells have meaning (as with imagery data), or when the map category values represent real quantities (as when category values reflect true elevation values). Map color manipulation can also aid visual recognition, and map printing.

The \# operator can be used to either convert map category values to their grey scale equivalents or to extract the red, green, or blue components of a raster map layer into separate raster map layers.

<div class="code">

    result = #map

</div>

converts each category value in *map* to a value in the range 0-255 which represents the grey scale level implied by the color for the category. If the map has a grey scale color table, then the grey level is what \#map evaluates to. Otherwise, it is computed as:

<div class="code">

     0.10 * red + 0.81 * green + 0.01 * blue

</div>

Alternatively, you can use:

<div class="code">

    result = y#map

</div>

to use the NTSC weightings:

<div class="code">

     0.30 * red + 0.59 * green + 0.11 * blue

</div>

Or, you can use:

<div class="code">

    result = i#map

</div>

to use equal weightings:

<div class="code">

     0.33 * red + 0.33 * green + 0.33 * blue

</div>

The \# operator has three other forms: r#map, g#map, b#map. These extract the red, green, or blue components in the named raster map, respectively. The GRASS shell script *[r.blend](r.blend.html)* extracts each of these components from two raster map layers, and combines them by a user-specified percentage. These forms allow color separates to be made. For example, to extract the red component from *map* and store it in the new 0-255 map layer *red*, the user could type:

<div class="code">

    red = r#map

</div>

To assign this map grey colors type:

<div class="code">

    r.colors map=red color=rules
    black
    white

</div>

To assign this map red colors type:

<div class="code">

    r.colors map=red color=rules
    black
    red

</div>

### <span id="functions">Functions</span>

The functions currently supported are listed in the table below. The type of the result is indicated in the last column. *F* means that the functions always results in a floating point value, *I* means that the function gives an integer result, and *\** indicates that the result is float if any of the arguments to the function are floating point values and integer if all arguments are integer.

<div class="code">

    function                description                                     type
    ---------------------------------------------------------------------------
    abs(x)                  return absolute value of x                      *
    acos(x)                 inverse cosine of x (result is in degrees)      F
    asin(x)                 inverse sine of x (result is in degrees)        F
    atan(x)                 inverse tangent of x (result is in degrees)     F
    atan(x,y)               inverse tangent of y/x (result is in degrees)   F
    ceil(x)                 the smallest integral value not less than x     *
    cos(x)                  cosine of x (x is in degrees)                   F
    double(x)               convert x to double-precision floating point    F
    eval([x,y,...,]z)       evaluate values of listed expr, pass results to z
    exp(x)                  exponential function of x                       F
    exp(x,y)                x to the power y                                F
    float(x)                convert x to single-precision floating point    F
    floor(x)                the largest integral value not greater than x   *
    graph(x,x1,y1[x2,y2..]) convert the x to a y based on points in a graph F
    graph2(x,x1[,x2,..],y1[,y2..])
                            alternative form of graph()                     F
    if                      decision options:                               *
    if(x)                   1 if x not zero, 0 otherwise
    if(x,a)                 a if x not zero, 0 otherwise
    if(x,a,b)               a if x not zero, b otherwise
    if(x,a,b,c)             a if x > 0, b if x is zero, c if x < 0
    int(x)                  convert x to integer [ truncates ]              I
    isnull(x)               check if x = NULL
    log(x)                  natural log of x                                F
    log(x,b)                log of x base b                                 F
    max(x,y[,z...])         largest value of those listed                   *
    median(x,y[,z...])      median value of those listed                    *
    min(x,y[,z...])         smallest value of those listed                  *
    mod(x,y)                return the modulus (the remainder) of x/y       *
    mode(x,y[,z...])        mode value of those listed                      *
    nmax(x,y[,z...])        largest value of those listed, excluding NULLs  *
    nmedian(x,y[,z...])     median value of those listed, excluding NULLs   *
    nmin(x,y[,z...])        smallest value of those listed, excluding NULLs *
    nmode(x,y[,z...])       mode value of those listed, excluding NULLs     *
    not(x)                  1 if x is zero, 0 otherwise
    pow(x,y)                x to the power y                                *
    rand(a,b)               random value x : a <= x < b                     *
    round(x)                round x to nearest integer                      I
    round(x,y)              round x to nearest multiple of y
    round(x,y,z)            round x to nearest y*i+z for some integer i
    sin(x)                  sine of x (x is in degrees)                     F
    sqrt(x)                 square root of x                                F
    tan(x)                  tangent of x (x is in degrees)                  F
    xor(x,y)                exclusive-or (XOR) of x and y                   I

</div>

<div class="code">

    Internal variables:
     row()                  current row of moving window                    I
     col()                  current col of moving window                    I
     nrows()                number of rows in computation region            I
     ncols()                number of columns in computation region         I
     x()                    current x-coordinate of moving window           F
     y()                    current y-coordinate of moving window           F
     ewres()                current east-west resolution                    F
     nsres()                current north-south resolution                  F
     area()                 area of current cell in square meters           F
     null()                 NULL value

</div>

Note, that the row() and col() indexing starts with 1.

### <span id="data-types-and-their-precision">Data types and their precision</span>

There are three data types that can be used within the mapcalc expression. They are defined with certain precision and within certain value range. The following table reports precision and value range info on AMD64 (x86-64) architectures compiled with GCC/CLANG. Note that although this setting is the most frequent one, the ranges could differ for different architectures.

<div class="code">

    data type               precision and value range info
    -------------------------------------------------------------------------------
     int                    a 32-bit integer with a range from -2,147,483,647 to
                            +2,147,483,647. The value -2,147,483,648 is reserved
                            for NODATA.
     float                  a 32-bit float (Float32) with a range from -3.4E38 to
                            3.4E38. However, the integer precision can be only
                            ensured between -16,777,216 and 16,777,216. If your
                            raster overpasses this range, it is strongly suggested
                            to use the type double instead.
     double                 a 64-bit float (Float64) with a range from -1.79E308 to
                            1.79E308. It is 8 bytes, 15-17 digits precision.
     null                   NULL value. Refer to section "NULL support" below.

</div>

Note that the value counter wraps around when the value overflows its range. E.g., if your expression is `a = int(2147483648)`, you will get NULL value. For expression `a = int(2147483649)`, you will reach the lowest value possible instead, i.e. -2147483647.

### <span id="floating-point-values-in-the-expression">Floating point values in the expression</span>

Floating point numbers are allowed in the expression. A floating point number is a number which contains a decimal point:

<div class="code">

        2.3   12.0   12.   .81

</div>

Floating point values in the expression are handled in a special way. With arithmetic and logical operators, if either operand is float, the other is converted to float and the result of the operation is float. This means, in particular that division of integers results in a (truncated) integer, while division of floats results in an accurate floating point value. With functions of type \* (see table above), the result is float if any argument is float, integer otherwise.

Note: If you calculate with integer numbers, the resulting map will be integer. If you want to get a float result, add the decimal point to integer number(s).

If you want floating point division, at least one of the arguments has to be a floating point value. Multiplying one of them by 1.0 will produce a floating-point result, as will using float():

<div class="code">

          r.mapcalc "ndvi = float(lsat.4 - lsat.3) / (lsat.4 + lsat.3)"

</div>

### <span id="null-support">NULL support</span>

- Division by zero should result in NULL.
- Modulus by zero should result in NULL.
- NULL-values in any arithmetic or logical operation should result in NULL. (however, &&& and \|\|\| are treated specially, as described below).
- The &&& and \|\|\| operators observe the following axioms even when x is NULL:
  <div class="code">

          x &&& false == false
          false &&& x == false
          x ||| true == true
          true ||| x == true

  </div>
- NULL-values in function arguments should result in NULL (however, if(), eval() and isnull() are treated specially, as described below).
- The eval() function always returns its last argument
- The situation for if() is:
  <div class="code">

      if(x)
          NULL if x is NULL; 0 if x is zero; 1 otherwise
      if(x,a)
          NULL if x is NULL; a if x is non-zero; 0 otherwise
      if(x,a,b)
          NULL if x is NULL; a if x is non-zero; b otherwise
      if(x,n,z,p)
          NULL if x is NULL; n if x is negative;
      z if x is zero; p if x is positive

  </div>
- The (new) function isnull(x) returns: 1 if x is NULL; 0 otherwise. The (new) function null() (which has no arguments) returns an integer NULL.
- Non-NULL, but invalid, arguments to functions should result in NULL.
  <div class="code">

      Examples:
      log(-2)
      sqrt(-2)
      pow(a,b) where a is negative and b is not an integer

  </div>

NULL support: Please note that any math performed with NULL cells always results in a NULL value for these cells. If you want to replace a NULL cell on-the-fly, use the isnull() test function in a if-statement.

Example: The users wants the NULL-valued cells to be treated like zeros. To add maps A and B (where B contains NULLs) to get a map C the user can use a construction like:

<div class="code">

    C = A + if(isnull(B),0,B)

</div>

**NULL and conditions:**

For the one argument form:

<div class="code">

    if(x) = NULL        if x is NULL
    if(x) = 0        if x = 0
    if(x) = 1        otherwise (i.e. x is neither NULL nor 0).

</div>

For the two argument form:

<div class="code">

    if(x,a) = NULL        if x is NULL
    if(x,a) = 0        if x = 0
    if(x,a) = a        otherwise (i.e. x is neither NULL nor 0).

</div>

For the three argument form:

<div class="code">

    if(x,a,b) = NULL    if x is NULL
    if(x,a,b) = b        if x = 0
    if(x,a,b) = a        otherwise (i.e. x is neither NULL nor 0).

</div>

For the four argument form:

<div class="code">

    if(x,a,b,c) = NULL    if x is NULL
    if(x,a,b,c) = a        if x > 0
    if(x,a,b,c) = b        if x = 0
    if(x,a,b,c) = c        if x < 0

</div>

More generally, all operators and most functions return NULL if \*any\* of their arguments are NULL.  
The functions if(), isnull() and eval() are exceptions.  
The function isnull() returns 1 if its argument is NULL and 0 otherwise. If the user wants the opposite, the ! operator, e.g. "!isnull(x)" must be used.

All forms of if() return NULL if the first argument is NULL. The 2, 3 and 4 argument forms of if() return NULL if the "selected" argument is NULL, e.g.:

<div class="code">

    if(0,a,b) = b    regardless of whether a is NULL
    if(1,a,b) = a    regardless of whether b is NULL

</div>

eval() always returns its last argument, so it only returns NULL if the last argument is NULL.

**Note**: The user cannot test for NULL using the == operator, as that returns NULL if either or both arguments are NULL, i.e. if x and y are both NULL, then "x == y" and "x != y" are both NULL rather than 1 and 0 respectively.  
The behaviour makes sense if the user considers NULL as representing an unknown quantity. E.g. if x and y are both unknown, then the values of "x == y" and "x != y" are also unknown; if they both have unknown values, the user doesn't know whether or not they both have the same value.

## <span id="notes">NOTES</span>

### <span id="usage-from-command-line">Usage from command line</span>

Extra care must be taken if the expression is given on the command line. Some characters have special meaning to the UNIX shell. These include, among others:

<div class="code">

    * ( ) > & |

</div>

It is advisable to put single quotes around the expression; e.g.:

<div class="code">

    'result = elevation * 2'

</div>

Without the quotes, the `*`, which has special meaning to the UNIX shell, would be altered and *r.mapcalc* would see something other than the `*`.

### <span id="multiple-computations">Multiple computations</span>

In general, it's preferable to do as much as possible in each r.mapcalc command. E.g. rather than:

<div class="code">

            r.mapcalc "$GIS_OPT_OUTPUT.r = r#$GIS_OPT_FIRST * .$GIS_OPT_PERCENT + (1.0 - .$GIS_OPT_PERCENT) * r#$GIS_OPT_SECOND"
            r.mapcalc "$GIS_OPT_OUTPUT.g = g#$GIS_OPT_FIRST * .$GIS_OPT_PERCENT + (1.0 - .$GIS_OPT_PERCENT) * g#$GIS_OPT_SECOND"
            r.mapcalc "$GIS_OPT_OUTPUT.b = b#$GIS_OPT_FIRST * .$GIS_OPT_PERCENT + (1.0 - .$GIS_OPT_PERCENT) * b#$GIS_OPT_SECOND"

</div>

use:

<div class="code">

        r.mapcalc <<EOF
            $GIS_OPT_OUTPUT.r = r#$GIS_OPT_FIRST * .$GIS_OPT_PERCENT + (1.0 - .$GIS_OPT_PERCENT) * r#$GIS_OPT_SECOND
            $GIS_OPT_OUTPUT.g = g#$GIS_OPT_FIRST * .$GIS_OPT_PERCENT + (1.0 - .$GIS_OPT_PERCENT) * g#$GIS_OPT_SECOND
            $GIS_OPT_OUTPUT.b = b#$GIS_OPT_FIRST * .$GIS_OPT_PERCENT + (1.0 - .$GIS_OPT_PERCENT) * b#$GIS_OPT_SECOND
            EOF

</div>

as the latter will read each input map only once.

### <span id="backwards-compatibility">Backwards compatibility</span>

For the backwards compatibility with GRASS 6, if no options are given, it manufactures `file=-` (which reads from stdin), so you can continue to use e.g.:

<div class="code">

    r.mapcalc < file

</div>

or:

<div class="code">

    r.mapcalc <<EOF
    foo = 1
    EOF

</div>

But unless you need compatibility with previous GRASS versions, use `file=` explicitly, as stated above.

When the map name contains uppercase letter(s) or a dot which are not allowed to be in module option names, the *r.mapcalc* command will be valid also without quotes:

<div class="code">

    r.mapcalc elevation_A=1
    r.mapcalc elevation.1=1

</div>

However, this syntax is not recommended as quotes as stated above more safe. Using quotes is both backwards compatible and valid in future.

### <span id="interactive-input-in-command-line">Interactive input in command line</span>

For formulas that the user enters from standard input (rather than from the command line), a line continuation feature now exists. If the user adds a backslash to the end of an input line, *r.mapcalc* assumes that the formula being entered by the user continues on to the next input line. There is no limit to the possible number of input lines or to the length of a formula.

If the *r.mapcalc* formula entered by the user is very long, the map title will contain only some of it, but most (if not all) of the formula will be placed into the history file for the *result* map.

### <span id="raster-mask-handling">Raster mask handling</span>

*r.mapcalc* follows the common GRASS behavior of raster mask handling, so the mask is only applied when reading an existing GRASS raster map. This implies that, for example, the command:

<div class="code">

    r.mapcalc "elevation_exaggerated = elevation * 3"

</div>

create a map with NULL cells for the masked-out cells if raster mask is active.

However, when creating a map which is not based on any map, e.g. a map from a constant:

<div class="code">

    r.mapcalc "base_height = 200.0"

</div>

the created raster map is limited only by a computation region but it is not affected by an active raster mask. This is expected because, as mentioned above, the mask is only applied when reading, not when writing a raster map. If the raster mask should be applied in this case, an `if()` function including the mask raster should be used, e.g. (assuming the mask is called `MASK`):

<div class="code">

    r.mapcalc "base_height = if(MASK, 200.0, null())"

</div>

When testing expressions related to mask handling keep in mind that when the raster mask is active, you don't see data in masked areas even if they are not NULL. See *[r.mask](r.mask.html)* for details.

### <span id="eval-function">eval function</span>

If the output of the computation should be only one map but the expression is so complex that it is better to split it to several expressions, the `eval` function can be used:

<div class="code">

    r.mapcalc << EOF
    eval(elev_200 = elevation - 200, \
         elev_5 = 5 * elevation, \
         elev_p = pow(elev_5, 2))
    elevation_result = (0.5 * elev_200) + 0.8 * elev_p
    EOF

</div>

This example uses unix-like `<< EOF` syntax to provide input to *r.mapcalc*.

Note that the temporary variables (maps) are not created and thus it does not matter whether they exists or not. In the example above, if map `elev_200` exists it will not be overwritten and no error will be generated. The reason is that the name `elev_200` now denotes the temporary variable (map) and not the existing map. The following parts of the expression will use the temporary `elev_200` and the existing `elev_200` will be left intact and will not be used. If a user want to use the existing map, the name of the temporary variable (map) must be changed.

### <span id="using-the-same-map-for-input-and-output-results">Using the same map for input and output results</span>

A map cannot be used both as an input and as an output as in this invalid expression `oldmap = oldmap + 1`, instead a subsequent rename using *[g.rename](g.rename.html)* is needed when the same name is desired:

<div class="code">

    r.mapcalc "newmap = oldmap + 1"
    g.rename raster=newmap,oldmap

</div>

### <span id="random-number-generator-initialization">Random number generator initialization</span>

The pseudo-random number generator used by the rand() function can be initialised to a specific value using the **seed** parameter. This can be used to replicate a previous calculation.

If rand() function is used and no seed is given, *r.mapcalc* will generate a seed, resulting in a different result for each run.

In either case, the seed will be written to the map's history, and can be seen using *r.info*.

If you want other people to be able to verify your results, it's preferable to use the **seed** parameter.

The values for a given seed depend on the computational region and on the number of rand() calls (not on the number of threads, **nprocs**).

## <span id="examples">EXAMPLES</span>

To compute the average of two raster map layers *a* and *b*:

<div class="code">

    ave = (a + b)/2

</div>

To form a weighted average:

<div class="code">

    ave = (5*a + 3*b)/8.0

</div>

To produce a binary representation of the raster map layer *a* so that category 0 remains 0 and all other categories become 1:

<div class="code">

    mapmask = a != 0

</div>

This could also be accomplished by:

<div class="code">

    mapmask = if(a)

</div>

To mask raster map layer *b* by raster map layer *a*:

<div class="code">

    result = if(a,b)

</div>

To change all values below 5 to NULL, keep 5 otherwise:

<div class="code">

    newmap = if(map<5, null(), 5)

</div>

To create a map with random values in a defined range. The precision of the input values determines the output precision (the resulting [raster map type](rasterintro.html#raster-format)):

<div class="code">

    # write result as integer map (CELL)
    random_int   = rand(-100,100)

    # write result as double precision floating point map (DCELL)
    random_dcell = rand(-100.0,100.0)

    # write result as single precision floating point map (FCELL)
    random_fcell = float(rand(-100.0,100.0))

</div>

The graph() function allows users to specify a x-y conversion using pairs of x,y coordinates. In some situations a transformation from one value to another is not easily established mathematically, but can be represented by a 2-D graph and then linearly interpolated. The graph() function provides the opportunity to accomplish this. An x-axis value is provided to the graph function along with the associated graph represented by a series of x,y pairs. The x values must be monotonically increasing (each larger than or equal to the previous). The graph function linearly interpolates between pairs. Any x value lower the lowest x value (i.e. first) will have the associated y value returned. Any x value higher than the last will similarly have the associated y value returned. Consider the request:

<div class="code">

    newmap = graph(map, 1,10, 2,25, 3,50)

</div>

X (map) values supplied and y (newmap) values returned:

<div class="code">

    0, 10
    1, 10
    1.5, 17.5
    2.9, 47.5
    4, 50
    100, 50

</div>

## <span id="known-issues">KNOWN ISSUES</span>

The *result* variable on the left hand side of the equation should not appear in the *expression* on the right hand side.

<div class="code">

    mymap = if( mymap > 0, mymap, 0)

</div>

Any maps generated by a *r.mapcalc* command only exist after the entire command has completed. All maps are generated concurrently, row-by-row (i.e. there is an implicit "for row in rows {...}" around the entire expression). Thus the `#`, `@`, and `[ ]` operators cannot be used on a map generated within same *r.mapcalc* command run. Consequently, the following (strikethrough code) does not work:

<div class="code">

    newmap = oldmap * 3.14
    othermap = newmap[-1, 0] / newmap[1, 0]

</div>

Continuation lines must end with a `\` and have *no* trailing white space (blanks or tabs). If the user does leave white space at the end of continuation lines, the error messages produced by *r.mapcalc* will be meaningless and the equation will not work as the user intended. This is particularly important for the `eval()` function.

Currently, there is no comment mechanism in *r.mapcalc*. Perhaps adding a capability that would cause the entire line to be ignored when the user inserted a \# at the start of a line as if it were not present, would do the trick.

The function should require the user to type "end" or "exit" instead of simply a blank line. This would make separation of multiple scripts separable by white space.

*r.mapcalc* does not print a warning in case of operations on NULL cells. It is left to the user to utilize the `isnull()` function.

## <span id="references">REFERENCES</span>

**[r.mapcalc: An Algebra for GIS and Image Processing](https://grass.osgeo.org/gdp/raster/mapcalc-algebra.pdf)**, by Michael Shapiro and Jim Westervelt, U.S. Army Construction Engineering Research Laboratory (March/1991).

**[Performing Map Calculations on GRASS Data: r.mapcalc Program Tutorial](https://grass.osgeo.org/history_docs/mapcalc.pdf)**, by Marji Larson, Michael Shapiro and Scott Tweddale, U.S. Army Construction Engineering Research Laboratory (December 1991)

Grey scale conversion is based on the C.I.E. x,y,z system where y represents luminance. See "Fundamentals of Digital Image Processing," by Anil K. Jain (Prentice Hall, NJ, 1989; p 67).

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.bitpattern](https://grass.osgeo.org/grass-stable/manuals/addons/r.bitpattern.html), [r.blend](r.blend.html), [r.colors](r.colors.html), [r.fillnulls](r.fillnulls.html), [r.mapcalc.simple](r.mapcalc.simple.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

Glynn Clements

## SOURCE CODE

Available at: [r.mapcalc source code](https://github.com/OSGeo/grass/tree/main/raster/r.mapcalc) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.mapcalc))

Latest change: Tuesday Nov 17 16:33:48 2026 in commit: e752337d0247ff83de32a3b7679d49b4a6e9374c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
