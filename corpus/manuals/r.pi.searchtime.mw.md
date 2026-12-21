<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.searchtime.mw*** - Individual-based dispersal model for connectivity analysis (time-based) using moving window

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [connectivity analysis](keywords.html#connectivity%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.searchtime.mw**  

</div>

**r.pi.searchtime.mw --help**  

<div id="synopsis">

**r.pi.searchtime.mw** \[-**ac**\] **input**=*name* \[**suitability**=*string*\] **output**=*name* \[**out_immi**=*string*\] **keyval**=*integer* **step_length**=*integer* \[**perception**=*integer*\] \[**multiplicator**=*float*\] **n**=*integer* **percent**=*float* **stats**=*string*\[,*string*,...\] \[**maxsteps**=*integer*\] \[**size**=*integer*\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

**-c**  
Include cost of the path in the calculation of steps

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
Name of input raster map

**suitability**=*string*  
Name of the costmap with values from 0-100

**output**=*name* **\[required\]**  
Name for output raster map

**out_immi**=*string*  
Name of the optional raster file for patch immigrants count

**keyval**=*integer* **\[required\]**  
Category value of the patches

**step_length**=*integer* **\[required\]**  
Length of a single step measured in pixels

**perception**=*integer*  
Perception range

**multiplicator**=*float*  
Attractivity of patches \[1-inf\]

**n**=*integer* **\[required\]**  
Number of individuals

**percent**=*float* **\[required\]**  
Percentage of individuals which must have arrived successfully to stop the model-run

**stats**=*string\[,*string*,...\]* **\[required\]**  
Statistical method to perform on the pathlengths of the individuals

Options: *average, variance, standard deviation, median, min, max*

**maxsteps**=*integer*  
Maximum steps for each individual

**size**=*integer*  
Size of the moving window

**title**=*"phrase"*  
Title for resultant raster map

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

Analysis of landscape connectivity using individual-based dispersal model inside a moving window. This module provides information about the patch connectivity within a moving window.

## <span id="notes">NOTES</span>

The suitability matrix impacts the step direction of individuals. If individuals are moving beyond the mapset borders the indivuals are set back to their original source patches.

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset: The patch relevance concerning connectivity are based on patches of the *landclass96* raster class 5 amd the time (amount of steps) from emigration to immigration is computed. The step length is set to 5 pixel, the output statistics are set to *average* time and *variance* of searchtime. For each patch 1000 individuals were released and the model stopped when at least 80% of all individuals sucessfully immigrated. The command below is computing the time for the whole landscape and the result is prompted to the screen  

<div class="code">

    r.pi.searchtime.mw input=landclass96 output=searchtime_mw1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000

</div>

for a graphical output a moving window size needs to be defined (here 7x7 pixel) and the amount of steps until immigration per moving window is provided in the output raster:

<div class="code">

    r.pi.searchtime.mw input=landclass96 output=searchtime_mw1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 size=7

</div>

setting the perception range to 10 pixel:

<div class="code">

    r.pi.searchtime.mw input=landclass96 output=searchtime_mw1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 size=7 perception=10

</div>

increasing the attraction to move towards patches to 10:

<div class="code">

    r.pi.searchtime.mw input=landclass96 output=searchtime_mw1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 size=7 multiplicator=10

</div>

the previous examples assumed a homogeneous matrix, a heterogenous matrix can be included using a raster file which values are taken as costs for movement (0-100):

<div class="code">

    # it is assumed that our species is a forest species and cannot move
    # through water, hence a cost of 100, does not like urban areas (class:
    # 6, cost: 10) but can disperse through shrubland (class 4, cost=1)
    # better than through grassland (class 3, cost: 2):
    r.mapcalc "suit_raster = if(landclass96==5,1,if(landclass96 == 1, 10, if (landclass96==3,2, if(landclass96==4,1,if(landclass96==6,100)))))"
    r.pi.searchtime.mw input=landclass96 output=searchtime1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 size=7 suitability=suit_raster

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.searchtime](r.pi.searchtime.html), [r.pi.searchtime.pr](r.pi.searchtime.pr.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.searchtime.mw source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.searchtime.mw) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.searchtime.mw))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
