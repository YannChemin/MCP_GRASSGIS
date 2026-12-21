<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.jpdf*** - From two series of input raster maps, calculates the joint probability function and outputs the probabilities of occurrence in the specified bins.

## KEYWORDS

[raster](raster.html), [series](topic_series.html)

## SYNOPSIS

<div id="name">

**r.jpdf**  

</div>

**r.jpdf --help**  

<div id="synopsis">

**r.jpdf** \[-**q**\] **output**=*name* **input1**=*string*\[,*string*,...\] **input2**=*string*\[,*string*,...\] **bins1**=*string*\[,*string*,...\] **bins2**=*string*\[,*string*,...\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-q**  
Run quietly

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

**output**=*name* **\[required\]**  
Prefix of output raster name, will be followed by bin numbers

**input1**=*string\[,*string*,...\]* **\[required\]**  
First set of input rasters

**input2**=*string\[,*string*,...\]* **\[required\]**  
Second set of input rasters

**bins1**=*string\[,*string*,...\]* **\[required\]**  
Start value, end value, and number of bins for first independent variable (from first set of inputs)

**bins2**=*string\[,*string*,...\]* **\[required\]**  
Start value, end value, and number of bins for second independent variable (from second set of inputs)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#input-series-of-different-lengths" class="toc">Input series of different lengths</a>
  - <a href="#memory-consumption" class="toc">Memory consumption</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.jpdf* reads two series of raster maps and calculates for each raster cell the joint probability density function of the two input series. The output is set of raster maps, each containing the probability within a range of values from the first set and a range from the second set. NULL values are ignored when calculating the JPDF.

The number of output raster maps is determined by the number of "bins" specified by the user using the parameters *input1* and *input2*. The users gives the range and density of bins with *input1=Start1,End1,Nbins1 input2=Start2,End2,Nbins2*. In this case the data from the first data set will be assigned to *Nbins1* intervals between *Start1* and *End1* and *Nbins2* intervals between *Start2* and *End2* for the second data set. In addition, *r.jpdf* will calculate extra bins for values below or above the start and end values given by the user. In total, the output will consist of (*Nbins1*+2)×(*Nbins2*+2) raster maps. The naming of the output rasters is *Prefix_N1_N2* where *Prefix* is given by the parameter *output*. *N1* and *N2* may contain leading zeros.

## <span id="notes">NOTES</span>

### <span id="input-series-of-different-lengths">Input series of different lengths</span>

Rasters from the two series of input data will be compared in the order in which they appear in the two lists. If one list is longer than the other, the trailing raster maps will be ignored.

### <span id="memory-consumption">Memory consumption</span>

The (*Nbins1*+2)×(*Nbins2*+2) raster maps are held in memory until the end of the processing. On the other hand, only one raster from each of the two series of input rasters will be held in memory.

## <span id="examples">EXAMPLES</span>

Using *r.jpdf* with wildcards:  

<div class="code">

    r.series input1="`g.list pattern='temperature*' sep=,`" input2="`g.list pattern='pressure*' sep=,`"\
             output=jpdf_temp_pres bins1=-20,40,10 bins2=950,1030,10

</div>

Note the *g.list* script also supports regular expressions for selecting map names.

## <span id="see-also">SEE ALSO</span>

*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.quantile](https://grass.osgeo.org/grass-stable/manuals/r.quantile.html), [r.series.accumulate](https://grass.osgeo.org/grass-stable/manuals/r.series.accumulate.html), [r.series.interp](https://grass.osgeo.org/grass-stable/manuals/r.series.interp.html), [r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

[Hints for large raster data processing](https://grasswiki.osgeo.org/wiki/Large_raster_data_processing)

## <span id="author">AUTHOR</span>

Thomas Huld

## SOURCE CODE

Available at: [r.jpdf source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.jpdf) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.jpdf))

Latest change: Thursday Mar 12 20:25:38 2026 in commit: f4d3298ce9c6a0f19819fd574945c52c2e0897be

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
