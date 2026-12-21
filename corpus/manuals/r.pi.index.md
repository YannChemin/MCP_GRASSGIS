<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.index*** - Basic patch based indices

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [fragmentation analysis](keywords.html#fragmentation%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.index**  

</div>

**r.pi.index --help**  

<div id="synopsis">

**r.pi.index** \[-**a**\] **input**=*name* **output**=*name* **keyval**=*integer* **method**=*string* \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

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
Raster map containing categories

**output**=*name* **\[required\]**  
Output patch-based result as raster map

**keyval**=*integer* **\[required\]**  
The value of the class to be analysed

**method**=*string* **\[required\]**  
Operation to perform on fragments

Options: *area, perimeter, shape, border, compactness, asymmetry, area-perimeter, fractal, ENN*

**title**=*"phrase"*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#bugs" class="toc">BUGS</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.pi.index* is a patch based fragmentation analysis package. Computation of basic fragmentation indices can be accomplished.

Available options for the index to be computed for patches within a certain class are: area (area), perimeter (perim), SHAPE (shape), Border-Index (bor), Compactness (comp), Asymmetry (asym), area-perimeter ratio (apr), fractal dimension (fract), distance to euclidean nearest neighbour (ENN).

## <span id="notes">NOTES</span>

The *Nearest Neighbour Index* (ENN) analyse the Euclidean Nearest Neighbour to the first neighbouring patch. The output value is in pixel and can be converted to a distance values using g.region resolution information. *r.pi.enn* and *r.pi.fnn* provide the same analysis concerning the first nearest neighbour (NN), but are extended to the n-th NN. However due to code construction does the *r.pi.index* distance analysis to first ENN perform faster. *Methods:* The *method* operators determine what algorithm is applied on the patches. *r.pi.index* can perform the following operations:

**Area**  
The *Area* computes the area of each patch.

**Perimeter**  
The *Perimeter* computes the perimeter of each patch.

**Area-Perimeter ratio**  
The *Area-Perimeter ratio* divides the patch perimeter by the area.

**SHAPE Index**  
The *SHAPE Index* divides the patch perimete by the minimum perimeter possible for a maximally compact patch of the corresponding patch area.

**Border Index**  
The *Border Index* ....

**Compactness Index**  
The *Compactness Index* ....

**Asymmetry Index**  
The *Border Index* ....

**Fractal Dimension Index**  
The *Fractal Dimension Index* ....

**Nearest Neighbour Index**  
The *Nearest Neighbour Index* computes the Euclidean distance to the first nearest neighbour patch.

## <span id="example">EXAMPLE</span>

Examples based on the North Carolina sample dataset are provided below. Indices are calculated for the landscape class 5 (forest). set region settings to used landcover class map:  

<div class="code">

    g.region rast=landclass96

</div>

computation of patch size (patch definition: 4-neighbourhood rule)

<div class="code">

    r.pi.index input=landclass96 output=landclass96_forestclass5_area keyval=5 method=area
    # improve colouring of resulting map:
    r.colors landclass96_forestclass5_area col=bgyr

</div>

computation of patch size (patch definition: 8-neighbourhood rule)

<div class="code">

    r.pi.index input=landclass96 output=landclass96_forestclass5_area keyval=5 method=area -a

</div>

computation of patch isolation (euclidean distance to 1. nearest neighbour; patch definition: 4-neighbourhood rule)

<div class="code">

    r.pi.index input=landclass96 output=landclass96_forestclass5_ENN keyval=5 method=ENN -a

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.enn](r.pi.enn.html), [r.pi.import](r.pi.import.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## <span id="bugs">BUGS</span>

Landscapes with more than 10 000 individual patches might cause a memory allocation error depending on the user's system.

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.index source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.index) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.index))

Latest change: Sunday Feb 15 05:33:58 2026 in commit: 14d04cbe0b53f8b0d1bebaf743ffc99bd151648a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
