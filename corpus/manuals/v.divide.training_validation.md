<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.divide.training_validation*** - divides data into training and validation data.

## KEYWORDS

[vector](vector.html), [sampling](topic_sampling.html), [statistics](keywords.html#statistics), [random](keywords.html#random), [stratified random sampling](keywords.html#stratified%20random%20sampling)

## SYNOPSIS

<div id="name">

**v.divide.training_validation**  

</div>

**v.divide.training_validation --help**  

<div id="synopsis">

**v.divide.training_validation** **input**=*name* \[**column**=*name*\] **training**=*name* **validation**=*name* \[**training_percent**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**column**=*name*  
Name of column with class information

**training**=*name* **\[required\]**  
Name for output vector map

**validation**=*name* **\[required\]**  
Name for output vector map

**training_percent**=*integer*  
Percent of data which should be selected as training data

Default: *30*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.divide.training_validation* divides data into training and validation data.

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.divide.training_validation in=classpoints column=lulc_int training=trainingpoints validation=validationpoints training_percent=30

</div>

## <span id="authors">AUTHORS</span>

Anika Bettge (main development) and Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [v.divide.training_validation source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/v.divide.training_validation) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/v.divide.training_validation))

Latest change: Friday Nov 13 07:49:55 2026 in commit: d5660e1e233023c35660168426bb229f9ffd64c4

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
