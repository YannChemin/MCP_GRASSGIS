<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.confusionmatrix*** - Calculates a confusion matrix and accuracies for a given classification using r.kappa.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [accuracy](keywords.html#accuracy), [classification](keywords.html#classification)

## SYNOPSIS

<div id="name">

**r.confusionmatrix**  

</div>

**r.confusionmatrix --help**  

<div id="synopsis">

**r.confusionmatrix** \[-**dm**\] \[**classification**=*name*\] \[**raster_reference**=*name*\] \[**vector_reference**=*name*\] \[**column**=*name*\] \[**label_column**=*name*\] \[**csvfile**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Description of the accuracies

**-m**  
Print output as a matrix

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

**classification**=*name*  
Name of raster map containing classification result

**raster_reference**=*name*  
Name of raster map containing reference classes

**vector_reference**=*name*  
Name of input vector map

Name of vector map containing reference classes

**column**=*name*  
Name of column in the vector map containing reference classes

**label_column**=*name*  
Name of column used as raster category labels

**csvfile**=*name*  
Name for output csv file containing confusion matrix and accuracies

If not given write to standard output

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.confusionmatrix* calculates the confusion matrix, overall, user and producer accuracies, the omission and commission errors and the Kappa coefficient of classification result using *r.kappa*.

## <span id="notes">NOTES</span>

The reference can be a raster map **raster_reference** or a vector map **vector_reference** with a **column** containing the class labels as integer numbers.

In case of vector reference, this map is rasterized according to the extent and resolution of the **classification** raster map.

## <span id="example">EXAMPLE</span>

Compute the confusion matrix as a CSV file including description of the accuracies:

<div class="code">

    r.confusionmatrix classification=classified raster_reference=trainingmap csvfile=test.csv -d

</div>

## <span id="see-also">SEE ALSO</span>

*[r.kappa](https://grass.osgeo.org/grass-stable/manuals/r.kappa.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.confusionmatrix source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.confusionmatrix) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.confusionmatrix))

Latest change: Wednesday Nov 11 12:34:41 2026 in commit: d42c58da1906fe3cc45a3a99b640e5a9557d2130

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
