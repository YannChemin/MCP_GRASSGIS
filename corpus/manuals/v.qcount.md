<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.qcount*** - Indices for quadrat counts of vector point lists.

## KEYWORDS

[vector](vector.html), [statistics](topic_statistics.html), [point pattern](keywords.html#point%20pattern)

## SYNOPSIS

<div id="name">

**v.qcount**  

</div>

**v.qcount --help**  

<div id="synopsis">

**v.qcount** \[-**g**\] **input**=*name* \[**layer**=*string*\] \[**output**=*name*\] **nquadrats**=*integer* **radius**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Print results in shell script style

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

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**output**=*name*  
Name for output quadrat centers map (number of points is written as category)

**nquadrats**=*integer* **\[required\]**  
Number of quadrats

**radius**=*float* **\[required\]**  
Quadrat radius

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.qcount* computes six different quadrat count statistics that provide a measure of how much an user defined point pattern departs from a complete spatial random point pattern.

Points are distributed following a complete spatial randomness (CSR) pattern if events are equally likely to occur anywhere within an area. There are two types departure from a CSR: regularity and clustering. Figure 1 gives an example of a complete random, regular and a clustered pattern.

<div align="center" style="margin: 10px">

![](v_qcount_1.png) ![](v_qcount_2.png) ![](v_qcount_3.png)  
*Figure 1: Realization of two-dimensional Poisson processes of 50 points on the unit square exhibiting (a) complete spatial randomness, (b) regularity, and (c) clustering.*

</div>

Various indices and statistics measure departure from CSR. The *v.qcount* function implements six different *quadrat count* indices that are described in Cressie (1991; p. 590-591)\[1\] and in Ripley (1981; p. 102-106)\[2\] and summarized in Table 1.

<div align="center" style="margin: 10px">

![](v_qcount_5.png)  
*Table 1: Indices for Quadrat Count Data. Adapted from Cressie \[1\], this table shows the statistics computed for the quadrats in Figure 2.*

</div>

These indices are computed as follows: *v.qcount* chooses **nquadrads** circular quadrats of radius **radius** such that they are completely within the bounds of the current region and no two quadrats overlap. The number of points falling within each quadrat are counted and indices are calculated to estimate the departure of point locations from complete spatial randomness. This is illustrated in Figure 2.

<div align="center" style="margin: 10px">

![](v_qcount_4.png)  
*Figure 2: Randomly placed quadrats (n = 100) with 584 sample points.*

</div>

The number of points is written as category to the **output** map (and not to an attribute table).

## <span id="notes">NOTES</span>

This program may not work properly with lat-long data. It uses *hypot()* in two files: *count.c* and *findquads.c*.

## <span id="known-issues">KNOWN ISSUES</span>

Timestamp not working for header part of counts output. (2000-10-28)

## <span id="references">REFERENCES</span>

**General references include:**

\[1\] Noel A. C. Cressie. *Statistics for Spatial Data*. Wiley Series in Probability and Mathematical Statistics. John Wiley & Sons, New York, NY, 1st edition, 1991.

\[2\] Brian D. Ripley. *Spatial Statistics*. John Wiley \\ Sons, New York, NY, 1981.

**References to the indices include:**

\[3\] R. A. Fisher, H. G. Thornton, and W. A. Mackenzie. The accuracy of the plating method of estimating the density of bacterial populations. *Annals of Applied Biology*, 9:325-359, 1922.

\[4\] F. N. David and P. G. Moore. Notes on contagious distributions in plant populations. *Annals of Botany*, 18:47-53, 1954.

\[5\] J. B. Douglas. Clustering and aggregation. *Sankhya B*, 37:398-417, 1975.

\[6\] M. Lloyd. Mean crowding. *Journal of Animal Ecology*, 36:1-30, 1967.

\[7\] M. Morista. Measuring the dispersion and analysis of distribution patterns. *Memoires of the Faculty of Science, Kyushu University, Series E. Biology*, 2:215-235, 1959.

**A more detailed background is given in the tutorial:**

\[8\] James Darrell McCauley 1993. Complete Spatial Randomness and Quadrat Methods - [GRASS Tutorial on v.qcount](https://grass.osgeo.org/history_docs/v_qcount_tutorial.pdf)

## <span id="see-also">SEE ALSO</span>

*[v.random](v.random.html), [v.distance](v.distance.html), [v.neighbors](v.neighbors.html), [v.perturb](v.perturb.html)*

## <span id="authors">AUTHORS</span>

[James Darrell McCauley](http://mccauley-usa.com/)  
when he was at: [Agricultural Engineering](http://ABE.www.ecn.purdue.edu/ABE/) [Purdue University](http://www.purdue.edu/)

Modified for GRASS 5.0 by Eric G. Miller (2000-10-28)  
Modified for GRASS 5.7 by R. Blazek (2004-10-14)

## SOURCE CODE

Available at: [v.qcount source code](https://github.com/OSGeo/grass/tree/main/vector/v.qcount) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.qcount))

Latest change: Thursday Sep 03 22:10:13 2026 in commit: f80363fb6df198dc4e4e2f6e73d9f15382bb5ec6

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
