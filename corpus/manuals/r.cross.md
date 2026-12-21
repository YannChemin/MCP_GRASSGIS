<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.cross*** - Creates a cross product of the category values from multiple raster map layers.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html)

## SYNOPSIS

<div id="name">

**r.cross**  

</div>

**r.cross --help**  

<div id="synopsis">

**r.cross** \[-**z**\] **input**=*string*\[,*string*,...\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Non-NULL data only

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

**input**=*string\[,*string*,...\]* **\[required\]**  
Names of 2-30 input raster maps

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#support-files" class="toc">SUPPORT FILES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.cross* creates an *output* raster map layer representing all unique combinations of category values in the raster input layers (**input=***name,name,name*, ...). At least two, but not more than 30, *input* map layers must be specified. The user must also specify a name to be assigned to the *output* raster map layer created by *r.cross*.

## <span id="options">OPTIONS</span>

With the **-z** flag NULL values are not crossed. This means that if a NULL value occurs in any input data layer, this combination is ignored, even if other data layers contain non-NULL data. In the example given below, use of the **-z** option would cause 3 categories to be generated instead of 5.

If the **-z** flag is not specified, then map layer combinations in which some values are NULL will be assigned a unique category value in the resulting output map.

Category values in the new *output* map layer will be the cross-product of the category values from these existing *input* map layers.

## <span id="example">EXAMPLE</span>

For example, suppose that, using two raster map layers, the following combinations occur:

<div class="code">

              map1   map2
              ___________
              NULL    1
              NULL    2
               1      1
               1      2
               2      4

</div>

*r.cross* would produce a new raster map layer with 5 categories:

<div class="code">

              map1   map2   output
              ____________________
              NULL    1       0
              NULL    2       1
               1      1       2
               1      2       3
               2      4       4

</div>

Note: The actual category value assigned to a particular combination in the *result* map layer is dependent on the order in which the combinations occur in the input map layer data and can be considered essentially random. The example given here is illustrative only.

## <span id="support-files">SUPPORT FILES</span>

The category file created for the *output* raster map layer describes the combinations of input map layer category values which generated each category. In the above example, the category labels would be:

<div class="code">

              category   category
              value      label
              ______________________________
                 0       layer1(0) layer2(1)
                 1       layer1(0) layer2(2)
                 2       layer1(1) layer2(1)
                 3       layer1(1) layer2(2)
                 4       layer1(2) layer2(4)

</div>

A random color table is also generated for the *output* map layer.

## <span id="see-also">SEE ALSO</span>

*[r.covar](r.covar.html), [r.stats](r.stats.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.cross source code](https://github.com/OSGeo/grass/tree/main/raster/r.cross) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.cross))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
