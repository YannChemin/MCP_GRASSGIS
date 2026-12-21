<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.normal*** - Tests for normality for vector points.

## KEYWORDS

[vector](vector.html), [statistics](topic_statistics.html), [points](keywords.html#points), [point pattern](keywords.html#point%20pattern)

## SYNOPSIS

<div id="name">

**v.normal**  

</div>

**v.normal --help**  

<div id="synopsis">

**v.normal** \[-**rl**\] **map**=*name* \[**layer**=*string*\] **tests**=*range*\[,*range*,...\] **column**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use only points in current region

**-l**  
Lognormality instead of normality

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

**tests**=*range\[,*range*,...\]* **\[required\]**  
Lists of tests (1-15)

E.g. 1,3-8,13

**column**=*name* **\[required\]**  
Name of attribute column

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.normal* computes tests of normality on vector points.

## <span id="notes">NOTES</span>

The tests that *v.normal* performs are indexed below. The tests that are performed are specified by giving an index, ranges of indices, or multiple thereof.

1.  Sample skewness and kurtosis
2.  Geary's a-statistic and an approximate normal transformation
3.  Extreme normal deviates
4.  D'Agostino's D-statistic
5.  Modified Kuiper V-statistic
6.  Modified Watson U^2-statistic
7.  Durbin's Exact Test (modified Kolmogorov)
8.  Modified Anderson-Darling statistic
9.  Modified Cramer-Von Mises W^2-statistic
10. Kolmogorov-Smirnov D-statistic (modified for normality testing)
11. Chi-Square test statistic (equal probability classes) and the number of degrees of freedom
12. Shapiro-Wilk W Test
13. Weisberg-Binghams W'' (similar to Shapiro-Francia's W')
14. Royston's extension of W for large samples
15. Kotz Separate-Families Test for Lognormality vs. Normality

## <span id="example">EXAMPLE</span>

Compute the sample skewness and kurtosis, Geary's a-statistic and an approximate normal transformation, extreme normal deviates, and Royston's W for the *random* vector points:

<div class="code">

    g.region raster=elevation -p
    v.random random n=200
    v.db.addtable random column="elev double precision"
    v.what.rast random rast=elevation column=elev
    v.normal random tests=1-3,14 column=elev

</div>

## <span id="see-also">SEE ALSO</span>

*[v.univar](v.univar.html)*

## <span id="authors">AUTHORS</span>

[James Darrell McCauley](http://mccauley-usa.com/) [\<darrell@mccauley-usa.com\>](mailto:darrell@mccauley-usa.com),  
when he was at: [Agricultural Engineering](https://engineering.purdue.edu/ABE/) [Purdue University](http://www.purdue.edu/)

## SOURCE CODE

Available at: [v.normal source code](https://github.com/OSGeo/grass/tree/main/vector/v.normal) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.normal))

Latest change: Thursday Sep 03 22:10:13 2026 in commit: f80363fb6df198dc4e4e2f6e73d9f15382bb5ec6

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
