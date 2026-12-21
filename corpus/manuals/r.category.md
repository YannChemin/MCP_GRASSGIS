<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.category*** - Manages category values and labels associated with user-specified raster map layers.

## KEYWORDS

[raster](raster.html), [category](topic_category.html)

## SYNOPSIS

<div id="name">

**r.category**  

</div>

**r.category --help**  

<div id="synopsis">

**r.category** **map**=*name* \[**cats**=*range*\[,*range*,...\]\] \[**values**=*float*\[,*float*,...\]\] \[**separator**=*character*\] \[**raster**=*name*\] \[**rules**=*name*\] \[**format**=*string*\] \[**label_format**=*string*\] \[**coefficients**=*mult1,offset1,mult2,offset2*\] \[**color_format**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**cats**=*range\[,*range*,...\]*  
Category values

Example: 1,3,7-9,13

**values**=*float\[,*float*,...\]*  
Comma separated value list

Example: 1.4,3.8,13

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *tab*

**raster**=*name*  
Raster map from which to copy category table

**rules**=*name*  
File containing category label rules (or "-" to read from stdin)

**format**=*string*  
Output format ('plain', 'json')

When the value is not 'plain' or 'json', the value is used as a default label or format string for dynamic labeling. This usage is deprecated and will be removed in a future release. Use parameter 'label_format' instead.

**label_format**=*string*  
Default label or format string for dynamic labeling

Used when no explicit label exists for the category

**coefficients**=*mult1,offset1,mult2,offset2*  
Dynamic label coefficients

Two pairs of category multiplier and offsets, for \$1 and \$2

**color_format**=*name*  
Color format

Color format for output values or none.

Options: *none, rgb, hex, triplet, hsv*

Default: *none*

**rgb**: output color in RGB format

**hex**: output color in HEX format

**triplet**: output color in colon-separated RGB format

**hsv**: output color in HSV format (experimental)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#input-from-a-file" class="toc">Input from a file</a>
  - <a href="#default-and-dynamic-category-labels" class="toc">Default and dynamic category labels</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#printing-categories" class="toc">Printing categories</a>
  - <a href="#adding-categories" class="toc">Adding categories</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.category* prints the category values and labels for the raster map layer specified by **map=***name* to standard output. You can also use it to set category labels for a raster map.

The user can specify all needed parameters on the command line, and run the program non-interactively. If the user does not specify any categories (e.g., using the optional **cats=***range*\[,*range*,...\] argument), then all the category values and labels for the named raster map layer that occur in the map are printed. The entire *map* is read using *[r.describe](r.describe.html)*, to determine which categories occur in the *map*. If a listing of categories is specified, then the labels for those categories only are printed. The *cats* may be specified as single category values, or as ranges of values. The user may also (optionally) specify that a field separator other than a space or tab be used to separate the category value from its corresponding category label in the output, by using the **separator=***character*\|*space*\|*tab* option (see example below). If no field separator is specified by the user, a tab is used to separate these fields in the output, by default.

The output is sent to standard output in the form of one category per line, with the category value first on the line, then an ASCII TAB character (or whatever single character or space is specified using the **separator** parameter), then the label for the category.

## <span id="notes">NOTES</span>

Any ASCII TAB characters which may be in the label are replaced by spaces.

The output from *r.category* can be redirected into a file, or piped into another program.

### <span id="input-from-a-file">Input from a file</span>

The **rules** option allows the user to assign category labels from values found in a file (without header). The label can refer to a single category, range of categories, floating point value, or a range of floating point values. The format is given as follows (when separator is set to colon; no white space must be used after the separator):

<div class="code">

    cat:Label
    val1:val2:Label

</div>

If the filename is given as "-", the category labels are read from `stdin`

### <span id="default-and-dynamic-category-labels">Default and dynamic category labels</span>

Default and dynamic category labels can be created for categories that are not explicitly labeled. The coefficient line can be followed by explicit category labels which override the format label generation.

<div class="code">

       0:no data
       2:   .
       5:   .             ## explicit category labels
       7:   .

</div>

explicit labels can be also of the form:

<div class="code">

       5.5:5:9 label description
       or
       15:30  label description

</div>

In the format line

- `$1` refers to the value `num*5.0+1000` (ie, using the first 2 coefficients)
- `$2` refers to the value `num*5.0+1005` (ie, using the last 2 coefficients)

`$1.2` will print `$1` with 2 decimal places.

Also, the form `$?xxx$yyy$` translates into `yyy` if the category is 1, xxx otherwise. The `$yyy$` is optional. Thus

`$1 meter$?s`

will become:  
`1 meter` (for category 1)  
`2 meters` (for category 2), etc.

`format='Elevation: $1.2 to $2.2 feet' ## Format Statement`  
`coefficients="5.0,1000,5.0,1005" ## Coefficients`

The format and coefficients above would be used to generate the following statement in creation of the format appropriate category string for category "num":

`sprintf(buff,"Elevation: %.2f to %.2f feet", num*5.0+1000, num*5.0*1005)`

Note: while both the format and coefficient lines must be present a blank line for the format string will effectively suppress automatic label generation.

To use a "`$`" in the label without triggering the plural test, put "`$$`" in the format string.

Use 'single quotes' when using a "`$`" on the command line to avoid unwanted shell substitution.

## <span id="examples">EXAMPLES</span>

North Carolina sample dataset:

### <span id="printing-categories">Printing categories</span>

<div class="code">

    r.category map=landclass96
    1   developed
    2   agriculture
    3   herbaceous
    4   shrubland
    5   forest
    6   water
    7   sediment

</div>

prints the values and labels associated with all of the categories in the *landclass96* raster map layer.

<div class="code">

    r.category map=landclass96 cats=2,5-7
    2   agriculture
    5   forest
    6   water
    7   sediment

</div>

prints only the category values and labels for *landclass96* map layer categories `2` and `5` through `7`.

<div class="code">

    r.category map=landclass96 cats=3,4 separator=comma
    3,herbaceous
    4,shrubland

</div>

prints the values and labels for *landclass96* map layer categories `3` and `4`, but uses "`,`" (instead of a tab) as the character separating the category values from the category values in the output.

<div class="code">

    r.category map=landclass96 cats=3,4 format=json

</div>

generates the following JSON output:

<div class="code">

    [
        {
            "category": 3,
            "label": "herbaceous"
        },
        {
            "category": 4,
            "label": "shrubland"
        }
    ]

</div>

### <span id="adding-categories">Adding categories</span>

Example for defining new category labels, using a colon as separator:

<div class="code">

    r.category diseasemap separator=":" rules=- << EOF
    1:potential absence
    2:potential presence
    EOF

</div>

This sets the category values 1 and 2 to respective text labels. Alternatively, the rules can be stored in an ASCII text file and loaded via the *rules* parameter.

## <span id="see-also">SEE ALSO</span>

UNIX Manual entries for *awk* and *sort*

*[d.what.rast](d.what.rast.html), [r.coin](r.coin.html), [r.describe](r.describe.html), [r.support](r.support.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory  
Hamish Bowman, University of Otago, New Zealand (label creation options)

## SOURCE CODE

Available at: [r.category source code](https://github.com/OSGeo/grass/tree/main/raster/r.category) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.category))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
