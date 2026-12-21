<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.nnstat*** - Indicates clusters, separations or random distribution of point set in 2D or 3D space.

## KEYWORDS

[vector](vector.html), [nearest neighbour analysis](topic_nearest_neighbour_analysis.html)

## SYNOPSIS

<div id="name">

**v.nnstat**  

</div>

**v.nnstat --help**  

<div id="synopsis">

**v.nnstat** \[-**2**\] **input**=*name* \[**area**=*float*\] \[**layer**=*string*\] \[**zcolumn**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-2**  
Force 2D NNA even if input is 3D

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

**area**=*float*  
2D: Area. If not specified, area of Minimum Enclosing Rectangle will be used.  
3D: Volume. If not specified, volume of Minimum Enclosing Box will be used.

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**zcolumn**=*name*  
Column with z coordinate (set for 2D vectors only if 3D NNA is required to be performed)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#comparison-of-2d-and-3d-nna" class="toc">Comparison of 2D and 3D NNA</a>
  - <a href="#comparison-of-various-datasets" class="toc">Comparison of various datasets</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references:" class="toc">REFERENCES:</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.nnstat* indicates clusters, separations or random distribution of point dataset in 2D or 3D space using Nearest Neighbour Analysis (NNA). The method is based on comparison of observed average distance between the nearest neighbours and the distance which would be expected if points in the dataset are distributed randomly. More detailed information about theoretical background is provided in ([Clark and Evans, 1954](https://web.archive.org/web/20171205194648/https://courses.washington.edu/bio480/Week1-PAPER-Clark_and_Evans1954.pdf)), ([Chandrasekhar, 1943, p. 86-87](https://doi.org/10.1103/RevModPhys.15.1)). Details about the module and testing are summarized in ([Stopkova, 2013](https://doi.org/10.14311/gi.11.2)).

## <span id="examples">EXAMPLES</span>

### <span id="comparison-of-2d-and-3d-nna">Comparison of 2D and 3D NNA</span>

On the example of dataset that contains 2000 randomly distributed points, basic settings of analysis dimension (2D or 3D) will be examined:

- **2D NNA** may be performed using **2D vector layer**. If 2D NNA is required to be performed using **3D vector layer**, <u>flag *-2*</u> should be marked. The results of both cases can be seen below.
  <div class="code">

      v.nnstat input=rand_2000_2d

  </div>

  Output in the command line:
  <table>
  <colgroup>
  <col style="width: 100%" />
  </colgroup>
  <tbody>
  <tr class="odd">
  <td><div class="code">
  <pre><code>                Input coordinates have been read...
                  Computing average distance between nearest neighbors...
                   100%
  &#10;
                  *** Nearest Neighbour Analysis results ***
                  Input settings .. 3D layer: 0 3D NNA: 0
                  Number of points .......... 2000
                  Area ...................... 398645718.651701 [units^2]
                  Density of points ......... 0.000005
                  Average distance between the nearest neighbours ........... 225.859 [units]
                  Average expected distance between the nearest neighbours .. 223.228 [units]
                  Ratio rA/rE ............... 1.011785
  &#10;                *** Results of two-tailed test of the mean ***
                  Null hypothesis: Point set is randomly distributed within the region.
                  Standard variate of the normal curve&gt; c = 1.008239
                  Null hypothesis IS NOT REJECTED at the significance level alpha = 0.05
              </code></pre>
  </div></td>
  </tr>
  </tbody>
  </table>

  <div class="code">

      v.nnstat input=rand_2000_3d -2

  </div>

  Output in the command line:
  <table>
  <colgroup>
  <col style="width: 100%" />
  </colgroup>
  <tbody>
  <tr class="odd">
  <td><div class="code">
  <pre><code>                Input coordinates have been read...
                  Computing average distance between nearest neighbors...
                   100%
  &#10;
                  *** Nearest Neighbour Analysis results ***
                  Input settings .. 3D layer: 1 3D NNA: 0
                  Number of points .......... 2000
                  Area ...................... 398645718.651701 [units^2]
                  Density of points ......... 0.000005
                  Average distance between the nearest neighbours ........... 225.859 [units]
                  Average expected distance between the nearest neighbours .. 223.228 [units]
                  Ratio rA/rE ............... 1.011785
  &#10;                *** Results of two-tailed test of the mean ***
                  Null hypothesis: Point set is randomly distributed within the region.
                  Standard variate of the normal curve&gt; c = 1.008239
                  Null hypothesis IS NOT REJECTED at the significance level alpha = 0.05
              </code></pre>
  </div></td>
  </tr>
  </tbody>
  </table>

  **NOTE:** Comparing the results of 2D NNA with results summarized in ([Stopkova, 2013](https://doi.org/10.14311/gi.11.2)), there can be seen small difference between the values of area. It is assumed to be caused by differences in transformed coordinates of the convex hull that have been computed using two versions of the module.
- **3D NNA** can be performed just using **3D vector layer**. If 3D NNA is required to be performed using **2D vector layer**, <u>name of the column in attribute table that contains elevation values</u> must be set. The results of both cases can be seen below.
  <div class="code">

      v.nnstat input=rand_2000_3d

  </div>

  Output in the command line:
  <table>
  <colgroup>
  <col style="width: 100%" />
  </colgroup>
  <tbody>
  <tr class="odd">
  <td><div class="code">
  <pre><code>                Input coordinates have been read...
                  Computing average distance between nearest neighbors...
                   100%
                  Reading 3D vertices...
                   100%
                  Constructing 3D hull...
                    99%
  &#10;                *** Nearest Neighbour Analysis results ***
                  Input settings .. 3D layer: 1 3D NNA: 1
                  Number of points .......... 2000
                  Volume .................... 398423031180.489197 [units^3]
                  Density of points ......... 0.000000
                  Average distance between the nearest neighbours ........... 346.072 [units]
                  Average expected distance between the nearest neighbours .. 323.531 [units]
                  Ratio rA/rE ............... 1.069670
  &#10;                *** Results of two-tailed test of the mean ***
                  Null hypothesis: Point set is randomly distributed within the region.
                  Standard variate of the normal curve&gt; c = 0.191691
                  Null hypothesis IS NOT REJECTED at the significance level alpha = 0.05
              </code></pre>
  </div></td>
  </tr>
  </tbody>
  </table>

  <div class="code">

      v.nnstat input=rand_2000_2d zcolumn=z

  </div>

  Output in the command line:
  <table>
  <colgroup>
  <col style="width: 100%" />
  </colgroup>
  <tbody>
  <tr class="odd">
  <td><div class="code">
  <pre><code>                Reading elevations from attribute table: 2000 records selected
                  Input coordinates have been read...
                  Computing average distance between nearest neighbors...
                   100%
                  Reading 3D vertices...
                   100%
                  Constructing 3D hull...
                    99%
  &#10;                *** Nearest Neighbour Analysis results ***
                  Input settings .. 3D layer: 0 .. 3D NNA: 1 .. zcolumn: z
                  Number of points .......... 2000
                  Volume .................... 398423031180.489197 [units^3]
                  Density of points ......... 0.000000
                  Average distance between the nearest neighbours ........... 346.072 [units]
                  Average expected distance between the nearest neighbours .. 323.531 [units]
                  Ratio rA/rE ............... 1.069670
  &#10;                *** Results of two-tailed test of the mean ***
                  Null hypothesis: Point set is randomly distributed within the region.
                  Standard variate of the normal curve&gt; c = 0.191691
                  Null hypothesis IS NOT REJECTED at the significance level alpha = 0.05
              </code></pre>
  </div></td>
  </tr>
  </tbody>
  </table>
- **Warning**: If flag *-2* is set up together with *zcolumn*, the flag will have higher priority and 2D NNA will be performed.

### <span id="comparison-of-various-datasets">Comparison of various datasets</span>

In ([Stopkova, 2013](https://doi.org/10.14311/gi.11.2)), there might be seen other examples (also clustered and dispersed datasets).

## <span id="todo">TODO</span>

- add **graphical output**

## <span id="see-also">SEE ALSO</span>

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html)*

## <span id="references:">REFERENCES:</span>

Stopkova, 2013: Extension of mathematical background for Nearest Neighbour Analysis in three-dimensional space, <https://doi.org/10.14311/gi.11.2>, <https://ojs.cvut.cz/ojs/index.php/gi/article/view/gi.11.2/2396>

## <span id="requirements">REQUIREMENTS</span>

- **LAPACK / BLAS** (libraries for numerical computing) for GMATH library (GRASS Numerical Library)  
  <https://www.netlib.org/lapack> (usually available on Linux distros)

## <span id="author">AUTHOR</span>

Eva Stopkova  
functions for computation of Minimum Bounding Box volume (Minimum Bounding Rectangle area) are based on functions for computing convex hull from the module *v.hull* (Aime, A., Neteler, M., Ducke, B., Landa, M.)

## SOURCE CODE

Available at: [v.nnstat source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.nnstat) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.nnstat))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
