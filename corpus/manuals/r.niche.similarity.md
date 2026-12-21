<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.niche.similarity*** - Computes niche overlap or similarity

## KEYWORDS

[raster](raster.html), [niche modelling](topic_niche_modelling.html)

## SYNOPSIS

<div id="name">

**r.niche.similarity**  

</div>

**r.niche.similarity --help**  

<div id="synopsis">

**r.niche.similarity** \[-**idcm**\] **maps**=*name*\[,*name*,...\] \[**output**=*name*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
I niche similarity

**-d**  
D niche similarity

**-c**  
Correlation

**-m**  
remove NA cells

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

**maps**=*name\[,*name*,...\]* **\[required\]**  
Input maps

**output**=*name*  
Name of output text file

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">Notes</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Module *r.niche.similarity* computes two metrics to quantify niche similarity or overlap between all pairs of input raster layers.

One is the niche equivalency or similarity for two species following Warren et al. (2008) based on Schoeners D (Schoener, 1968). This metric ranges from 0 to 1, representing respectively no overlap and an identical distribution.

The other is the niche overlap metric which indicates the niche overlap from predictions of species distributions with the I similarity statistic of Warren et al. (2009), which is based on Hellinger Distances (van der Vaart, 1998). The statistic ranges from 0 (no overlap) to 1 (the distributions are identical).

By default the results are written to screen, but they can also be written to a text file with two columns for the names of each pair of rasters, a third column for the type of statistic (D or I) and a fourth column for the D or I statistic.

## <span id="notes">Notes</span>

This implementation is especially suitable if you are working with very large data sets. Results were checked against the nicheOverlap function in the dismo package for R.

If any of the input maps include NODATA cells, these should normally not be included. To ensure this, the **-m** flag can be set to remove them. This mimics the default behaviour of the [nicheOverlap](https://search.r-project.org/CRAN/refmans/dismo/html/nicheOverlap.html) function in the R dismo package. Depending on what the NODATA represents, an alternative approcah is to replace the NODATA with 0 values before running *r.niche.overlap*.

![](r_niche_similarity.png)

*Figure 1. with the -m flag set, areas with NODATA in any of the input maps are ignored.*

## <span id="example">EXAMPLE</span>

Create two random rasters

<div class="code">

    # Set region
    g.region rows=18 cols=36 w=10 s=10 res=0.1

    # Create rasters r1 and r2
    r.mapcalc 'r1 = rand(0.0,1.0)' seed=0
    r.mapcalc 'r1 = rand(0.0,1.0)' seed=1

</div>

Compute the I and D

<div class="code">

    # Create rasters r1 and r2
    r.niche.similarity -i -d maps=r1,r2

</div>

## <span id="references">REFERENCES</span>

- Warren, D. L., Glor, R. E., & Turelli, M. 2008. Environmental Niche Equivalency Versus Conservatism: Quantitative Approaches to Niche Evolution. Evolution 62(11): 2868-2883
- Warren, D. L., R. E. Glor, and M. Turelli. 2010. ENMTools: a toolbox for comparative studies of environmental niche models. Ecography 33:607-611.
- Robert J. Hijmans, Steven Phillips, John Leathwick and Jane Elith (2013). dismo: Species distribution modeling. R package version 0.8-5. <http://CRAN.R-project.org/package=dismo>
- Christoph Heibl and Clement Calenge (2012). phyloclim: Integrating Phylogenetics and Climatic Niche Modeling. R package version 0.9-0. <http://CRAN.R-project.org/package=phyloclim>

## <span id="author">AUTHOR</span>

Paulo van Breugel, [Ecodiv.earth](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.niche.similarity source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.niche.similarity) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.niche.similarity))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
