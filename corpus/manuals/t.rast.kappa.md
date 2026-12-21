<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.kappa*** - Calculate kappa parameter in a space time raster dataset

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [statistics](keywords.html#statistics)

## SYNOPSIS

<div id="name">

**t.rast.kappa**  

</div>

**t.rast.kappa --help**  

<div id="synopsis">

**t.rast.kappa** \[-**klp**\] **strds**=*name* \[**output**=*name*\] \[**weight**=*string*\] \[**where**=*sql_query*\] \[**splittingday**=*string*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Use r.kappa module instead SciKit-Learn Laboratory metrics.kappa

**-l**  
Use memory swap

**-p**  
Pixel by pixel analysis along different years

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

**strds**=*name* **\[required\]**  
Name of the input space time raster dataset

**output**=*name*  
Name for the output file or "-" in case stdout should be used

Default: *-*

**weight**=*string*  
Specifies the weight matrix for the calculation

Options: *linear, quadratic*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**splittingday**=*string*  
Specifies the day to split the space time raster dataset in two groups, isotime format

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#using-r.kappa-as-backend" class="toc">Using r.kappa as backend</a>
  - <a href="#using-scikit-learn-as-backend,-text-as-output" class="toc">Using SciKit-Learn as backend, text as output</a>
  - <a href="#using-scikit-learn-as-backend,-map-as-output" class="toc">Using SciKit-Learn as backend, map as output</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The t.rast.kappa calculate kappa parameter in a space time raster dataset. It can calculate kappa values using two different algorithm, the one provided by [r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) and the one provided by [SciKit-Learn metrics](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) library

## <span id="example">EXAMPLE</span>

### <span id="using-r.kappa-as-backend">Using r.kappa as backend</span>

In this example t.rast.kappa is using [r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) as backend, it return the results inside the */tmp*em\> directory into files with *mystrds* as prefix. *weight* option is not considered using [r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html) as backend.

<div class="code">

            t.rast.kappa -k strds=mystrds output=/tmp/mystrds
        

</div>

### <span id="using-scikit-learn-as-backend,-text-as-output">Using SciKit-Learn as backend, text as output</span>

In this example t.rast.kappa is using <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html" target="_blank">SciKit-Learn metrics</a> library as backend, without *output* option, the module print the results to standard output

<div class="code">

            t.rast.kappa strds=mystrds where="start_time >= '1999-12-01' weight='linear'
        

</div>

### <span id="using-scikit-learn-as-backend,-map-as-output">Using SciKit-Learn as backend, map as output</span>

In this example t.rast.kappa is using <a href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html" target="_blank">SciKit-Learn metrics</a> library as backend, the output is a map with the kappa values calculated for each pixel. The *splittingday* option is required to split the space time raster dataset in two groups and analyze them; the two groups must have the same number of maps, otherwise and error will be reported.

<div class="code">

            t.rast.kappa -p strds=mystrds output=mykappa splittingday='2005-01-01'
        

</div>

## <span id="see-also">SEE ALSO</span>

[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html)

## <span id="author">AUTHOR</span>

Luca Delucchi, *Fondazione Edmund Mach*

## SOURCE CODE

Available at: [t.rast.kappa source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.kappa) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.kappa))

Latest change: Friday Feb 20 18:45:23 2026 in commit: 97019d6b5166779ce787eb7767922c1a51ceb4ff

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
