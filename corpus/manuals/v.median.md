<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.median*** - Return the barycenter of a cloud of point.

## KEYWORDS

[vector](vector.html)

## SYNOPSIS

<div id="name">

**v.median**  

</div>

**v.median --help**  

<div id="synopsis">

**v.median** **input**=*name* \[**output**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of vector map to pack up

**output**=*string*  
Name for output file ('-' for standard output)

Default: *-*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.median* create the median point of a cloud of point.

## <span id="example">EXAMPLE</span>

Return the median point to the standard output

<div class="code">

    v.median input=random_point

    12.588035|42.664944

</div>

Create a vector with the median point

<div class="code">

    v.median input=random_point output=median_random_point

</div>

## <span id="authors">AUTHORS</span>

Luca Delucchi, Fondazione E. Mach (Italy)

## SOURCE CODE

Available at: [v.median source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.median) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.median))

Latest change: Friday Jul 17 15:14:47 2026 in commit: 740df11c60f2f007d14557cf9456bc57c24389ff

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
