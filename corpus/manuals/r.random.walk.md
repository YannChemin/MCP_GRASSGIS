<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.random.walk*** - Performs a 2D random walk inside the computational region and returns the resulting walk.

## KEYWORDS

[raster](raster.html), [random](topic_random.html), [walk](keywords.html#walk), [surface](keywords.html#surface), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.random.walk**  

</div>

**r.random.walk --help**  

<div id="synopsis">

**r.random.walk** \[-**ast**\] **output**=*name* \[**steps**=*integer*\] \[**directions**=*string*\] \[**memory**=*memory in MB*\] \[**seed**=*integer*\] \[**nprocs**=*integer*\] \[**nwalkers**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Perform a self-avoiding random walk

**-s**  
Generate random seed (result is non-deterministic).

**-t**  
Each walker starts from the same point.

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

**steps**=*integer*  
How many steps to take during walk.

Default: *100000*

**directions**=*string*  
How many directions should be used during walk.

Options: *4, 8*

Default: *4*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**seed**=*integer*  
Seed for random number generator

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**nwalkers**=*integer*  
Number of walkers.

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.random.walk* module generates a 2D random walk across the current computational region. The module provides control of the number of steps and directions (4 or 8) a walker can take and allows the walker's behavior to be set to be self-avoiding (Madras et al., 1996) or allow revisits. The output displays the frequency the walker visited each cell or the average frequency. The module can run multiple walks in parallel. It either samples the same starting location for each walk or generates a unique starting position for each walker.

## <span id="example">EXAMPLE</span>

Using the North Carolina full sample dataset:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate smoothed random walk from a single starting locations.
    r.random.walk -at output=random_walk_smooth_paths directions=8 steps=100000 memory=1800 seed=1 nprocs=6 nwalkers=100

</div>

<img src="r_random_walk_example.png" data-border="0" width="600" />  
Smoothed random walk (Single Starting Location)

<div class="code">

    # calculate smoothed random walk from a multiple starting locations.
    r.random.walk -as output=random_walk_smooth directions=8 steps=100000 memory=1800 nprocs=6 nwalkers=100

</div>

<img src="r_random_walk_example_2.png" data-border="0" width="600" />  
Smoothed random walk (Multiple Starting Locations)

## <span id="see-also">SEE ALSO</span>

[r.surf.fractal](https://grass.osgeo.org/grass-stable/manuals/r.surf.fractal.html), [r.surf.random](https://grass.osgeo.org/grass-stable/manuals/r.surf.random.html)

## <span id="author">AUTHOR</span>

Corey T. White, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.random.walk source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.random.walk) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.random.walk))

Latest change: Tuesday Aug 25 21:12:35 2026 in commit: ab57a482357b3a01a29f6263d4a556582744899c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
