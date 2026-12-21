<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.perturb*** - Random location perturbations of vector points.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [statistics](keywords.html#statistics), [random](keywords.html#random), [point pattern](keywords.html#point%20pattern), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**v.perturb**  

</div>

**v.perturb --help**  

<div id="synopsis">

**v.perturb** \[-**sb**\] **input**=*name* \[**layer**=*string*\] **output**=*name* \[**distribution**=*string*\] **parameters**=*float*\[,*float*,...\] \[**minimum**=*float*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Generate random seed (result is non-deterministic)

**-b**  
Do not build topology

Advantageous when handling a large number of points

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

**output**=*name* **\[required\]**  
Name for output vector map

**distribution**=*string*  
Distribution of perturbation

Options: *uniform, normal*

Default: *uniform*

**parameters**=*float\[,*float*,...\]* **\[required\]**  
Parameter(s) of distribution

If the distribution is uniform, only one parameter, the maximum, is needed. For a normal distribution, two parameters, the mean and standard deviation, are required.

**minimum**=*float*  
Minimum deviation in map units

Default: *0.0*

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#random,-uniformly-distributed-selection" class="toc">Random, uniformly distributed selection</a>
  - <a href="#normal-distributed-selection" class="toc">Normal distributed selection</a>
  - <a href="#normal-distributed-selection-with-a-minimum-value" class="toc">Normal distributed selection with a minimum value</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.perturb* reads a vector map of points and writes the same points but *perturbs* the eastings and northings by adding either a uniform or normal delta value. Perturbation means that a variating spatial deviation is added to the coordinates.

## <span id="notes">NOTES</span>

The uniform distribution is always centered about zero. The associated *parameter* is constrained to be positive and specifies the maximum of the distribution; the minimum is the negation of that parameter. Do perturb into a ring around the center, the *minimum* parameter can be used.

Usually, the mean (first parameter) of the normal distribution is zero (i.e., the distribution is centered at zero). The standard deviation (second parameter) is naturally constrained to be positive.

Output vector points are not guaranteed to be contained within the current geographic region.

## <span id="examples">EXAMPLES</span>

### <span id="random,-uniformly-distributed-selection">Random, uniformly distributed selection</span>

To create a random, uniformly distributed selection of possible new points with a radius of 100,000 map units, use the following command:

<div class="code">

    v.perturb input=comm_colleges output=uniform_perturb parameters=100000

</div>

Your map should look similar to this figure:

<div align="center" style="margin: 10px">

<img src="v_perturb_uniform.png" data-border="0" alt="v.perturb uniform distribution example" />  
*Figure: Map showing the actual community college points and uniformly random chosen points.*

</div>

### <span id="normal-distributed-selection">Normal distributed selection</span>

For a normal distribution with a mean of 5000 and standard deviation of 2000, use the following command:

<div class="code">

    v.perturb input=comm_colleges output=normal_perturb distribution=normal parameters=5000,2000

</div>

<div align="center" style="margin: 10px">

<img src="v_perturb_normal.png" data-border="0" alt="v.perturb normal distribution example" />  
*Figure: Map showing the actual community college points and normally random chosen and colored points. Notice that each point is closer to the original point.*

</div>

### <span id="normal-distributed-selection-with-a-minimum-value">Normal distributed selection with a minimum value</span>

In order to include a minimum value of 500, use the following command:

<div class="code">

    v.perturb input=comm_colleges output=min_perturb distribution=normal parameters=100000,1000 minimum=500

</div>

## <span id="see-also">SEE ALSO</span>

*[v.random](v.random.html), [v.univar](v.univar.html)*

## <span id="authors">AUTHORS</span>

[James Darrell McCauley](http://mccauley-usa.com/)  
when he was at: [Agricultural Engineering](http://ABE.www.ecn.purdue.edu/ABE/) [Purdue University](http://www.purdue.edu/)

Random number generators originally written in FORTRAN by Wes Peterson and translated to C using *f2c*.

## SOURCE CODE

Available at: [v.perturb source code](https://github.com/OSGeo/grass/tree/main/vector/v.perturb) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.perturb))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
