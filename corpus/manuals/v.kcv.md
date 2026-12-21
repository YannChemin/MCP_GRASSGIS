<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.kcv*** - Randomly partition points into test/train sets.

## KEYWORDS

[vector](vector.html), [statistics](topic_statistics.html), [points](keywords.html#points), [point pattern](keywords.html#point%20pattern), [sampling](keywords.html#sampling)

## SYNOPSIS

<div id="name">

**v.kcv**  

</div>

**v.kcv --help**  

<div id="synopsis">

**v.kcv** **map**=*name* \[**layer**=*string*\] **npartitions**=*integer* \[**column**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**npartitions**=*integer* **\[required\]**  
Number of partitions

Must be \> 1

**column**=*name*  
Name for new column to which partition number is written

Default: *part*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.kcv* randomly divides a points lists into *k* sets of test/train data (for **npartitions**-fold **c**ross **v**alidation). Test partitions are mutually exclusive. That is, a point will appear in only one test partition and *k-1* training partitions. The module generates a random point using the selected random number generator and then finds the closest point to it. This site is removed from the candidate list (meaning that it will not be selected for any other test set) and saved in the first test partition file. This is repeated until enough points have been selected for the test partition. The number of points chosen for test partitions depends upon the number of sites available and the number of partitions chosen (this number is made as consistent as possible while ensuring that all sites will be chosen for testing). This process of filling up a test partition is done *k* times.

## <span id="notes">NOTES</span>

An ideal random sites generator will follow a Poisson distribution and will only be as random as the original sites. This module simply divides vector points up in a random manner.

Be warned that random number generation occurs over the intervals defined by the current region of the map.

This program may not work properly with Lat-long data.

## <span id="examples">EXAMPLES</span>

All examples are based on the North Carolina sample dataset.

<div class="code">

    g.copy vect=geonames_wake,my_geonames_wake
    v.kcv map=my_geonames_wake column=part npartitions=10

</div>

<div class="code">

    g.copy vect=geodetic_pts,my_geodetic_pts
    v.kcv map=my_geodetic_pts column=part npartitions=10

</div>

## <span id="see-also">SEE ALSO</span>

*[v.random](v.random.html), [g.region](g.region.html)*

## <span id="authors">AUTHORS</span>

James Darrell McCauley,  
when he was at: [Agricultural Engineering](http://ABE.www.ecn.purdue.edu/ABE/) [Purdue University](http://www.purdue.edu/)

27 Jan 1994: fixed RAND_MAX for Solaris 2.3  
13 Sep 2000: released under GPL  
Updated to 5.7 Radim Blazek 10 / 2004  
OGR support by Martin Landa (2009)  
Speed-up by Jan Vandrol and Jan Ruzicka (2013)

## SOURCE CODE

Available at: [v.kcv source code](https://github.com/OSGeo/grass/tree/main/vector/v.kcv) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.kcv))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
