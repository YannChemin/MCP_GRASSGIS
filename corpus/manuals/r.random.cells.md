<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.random.cells*** - Generates random cell values with spatial dependence.

## KEYWORDS

[raster](raster.html), [sampling](topic_sampling.html), [random](keywords.html#random), [autocorrelation](keywords.html#autocorrelation)

## SYNOPSIS

<div id="name">

**r.random.cells**  

</div>

**r.random.cells --help**  

<div id="synopsis">

**r.random.cells** **output**=*name* **distance**=*float* \[**ncells**=*integer*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

**distance**=*float* **\[required\]**  
Maximum distance of spatial correlation (value \>= 0.0)

**ncells**=*integer*  
Maximum number of cells to be created

Options: *1-*

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#detailed-parameter-description" class="toc">Detailed parameter description</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#random-cells-in-given-distances" class="toc">Random cells in given distances</a>
  - <a href="#limited-number-of-random-points" class="toc">Limited number of random points</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.random.cells* generates a random sets of raster cells that are at least **distance** apart. The cells are numbered from 1 to the numbers of cells generated, all other cells are NULL (no data). Random cells will not be generated in areas masked off.

### <span id="detailed-parameter-description">Detailed parameter description</span>

**output**  
Random cells. Each random cell has a unique non-zero cell value ranging from 1 to the number of cells generated. The heuristic for this algorithm is to randomly pick cells until there are no cells outside of the chosen cell's buffer of radius **distance**.

**distance**  
Determines the minimum distance the centers of the random cells will be apart.

**seed**  
Specifies the random seed that *r.random.cells* will use to generate the cells. If the random seed is not given, *r.random.cells* will get a seed from the process ID number.

## <span id="notes">NOTES</span>

The original purpose for this program was to generate independent random samples of cells in a study area. The **distance** value is the amount of spatial autocorrelation for the map being studied.

## <span id="examples">EXAMPLES</span>

### <span id="random-cells-in-given-distances">Random cells in given distances</span>

North Carolina sample dataset example:

<div class="code">

    g.region n=228500 s=215000 w=630000 e=645000 res=100 -p
    r.random.cells output=random_500m distance=500

</div>

### <span id="limited-number-of-random-points">Limited number of random points</span>

Here is another example where we will create given number of vector points with the given minimal distances. Let's star with setting the region (we use large cells here):

<div class="code">

    g.region raster=elevation
    g.region rows=20 cols=20 -p

</div>

Then we generate random cells and we limit their count to 20:

<div class="code">

    r.random.cells output=random_cells distance=1500 ncells=20 seed=200

</div>

Finally, we convert the raster cells to points using *[r.to.vect](r.to.vect.html)* module:

<div class="code">

    r.to.vect input=random_cells output=random_points type=point

</div>

An example of the result is at the Figure below on the left in comparison with the result without the cell limit on the right.

Additionally, we can use *[v.perturb](v.perturb.html)* module to add random spatial deviation to their position so that they are not perfectly aligned with the grid. We cannot perturb the points too much, otherwise we might seriously break the minimal distance we set earlier.

<div class="code">

    v.perturb input=random_points output=random_points_moved parameters=50 seed=200

</div>

In the above examples, we were using fixed seed. This is advantageous when we want to generate (pseudo) random data, but we want to get reproducible results at the same time.

![Cells and points filling the space](r_random_cells.png)

*Figure: Generated cells with limited number of cells (upper left), derived vector points (lower left), cells without a count limit (upper right) and corresponding vector points (lower right)*

## <span id="references">REFERENCES</span>

Random Field Software for GRASS by Chuck Ehlschlaeger

As part of my dissertation, I put together several programs that help GRASS (4.1 and beyond) develop uncertainty models of spatial data. I hope you find it useful and dependable. The following papers might clarify their use:

- Ehlschlaeger, C.R., Shortridge, A.M., Goodchild, M.F., 1997. Visualizing spatial data uncertainty using animation. Computers & Geosciences 23, 387-395. doi:10.1016/S0098-3004(97)00005-8
- [Modeling Uncertainty in Elevation Data for Geographical Analysis](http://www.geo.hunter.cuny.edu/~chuck/paper.html), by Charles R. Ehlschlaeger, and Ashton M. Shortridge. Proceedings of the 7th International Symposium on Spatial Data Handling, Delft, Netherlands, August 1996.
- [Dealing with Uncertainty in Categorical Coverage Maps: Defining, Visualizing, and Managing Data Errors](http://www.geo.hunter.cuny.edu/~chuck/acm/paper.html), by Charles Ehlschlaeger and Michael Goodchild. Proceedings, Workshop on Geographic Information Systems at the Conference on Information and Knowledge Management, Gaithersburg MD, 1994.
- [Uncertainty in Spatial Data: Defining, Visualizing, and Managing Data Errors](http://www.geo.hunter.cuny.edu/~chuck/gislis/gislis.html), by Charles Ehlschlaeger and Michael Goodchild. Proceedings, GIS/LIS'94, pp. 246-253, Phoenix AZ, 1994.

## <span id="see-also">SEE ALSO</span>

*[r.random.surface](r.random.surface.html), [r.random](r.random.html), [v.random](v.random.html), [r.to.vect](r.to.vect.html), [v.perturb](v.perturb.html)*

## <span id="author">AUTHOR</span>

Charles Ehlschlaeger; National Center for Geographic Information and Analysis, University of California, Santa Barbara

## SOURCE CODE

Available at: [r.random.cells source code](https://github.com/OSGeo/grass/tree/main/raster/r.random.cells) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.random.cells))

Latest change: Saturday Nov 14 14:15:50 2026 in commit: 6358c30c9053687ad7b9934696c2437ea2970b73

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
