# r.pi.searchtime.pr

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.searchtime.pr`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Individual-based dispersal model for connectivity analysis 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| suitability |  |  |  |  | Name of the costmap with values from 0-100 |
| out_immi |  |  |  |  | Name of the optional raster file for patch immigrants count |
| keyval |  |  |  |  | Category value of the patches |
| step_length |  |  |  |  | Length of a single step measured in pixels |
| perception |  |  |  |  | Perception range |
| multiplicator |  |  |  |  | Attractivity of patches [1-inf] |
| n |  |  |  |  | Number of individuals |
| percent |  |  |  |  | Percentage of individuals which must have arrived successfully |
| stats |  |  |  |  |  |
| dif_stats |  |  |  |  | Statistical method to perform on the difference values |
| maxsteps |  |  |  |  | Maximum steps for each individual |
| out_freq |  |  |  |  | Output an intermediate state of simulation each [out_freq] steps |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `main.c`: `main@38`
- `search.c`: `test_output@15`, `sort_frag@76`, `pick_dir@109`, `init_individuals@148`, `set_back@184`, `set_pixels@204`, `calculate_displacement@249`, `indi_step@344`

## Documentation found in the project

<!-- source: r.pi.searchtime.pr.html -->

## DESCRIPTION

Analysis of patch relevance to maintain the landscape connectivity using individual-based dispersal model for connectivity analysis (time-based).

This modules provides information about the importance of single patches for maintaining the connectivity of individual fragments derived of a landcover classification. Unlike *r.pi.energy.pr* this module provides information about the differences in time from emigration to immigration. The individual based dispersal model results are based on the step length and range, the perception distance and the attractivity to move towards patches.

## NOTES

The suitability matrix impacts the step direction of individuals. If individuals are moving beyond the mapset borders the indivuals are set back to their original source patches.

## EXAMPLE

An example for the North Carolina sample dataset:

The patch relevance concerning connectivity are based on patches of the *landclass96* raster class 5 amd the time (amount of steps) from emigration to immigration is computed. The step length is set to 5 pixel, the output statistics are set to *average* time and *variance* of searchtime. For each patch 1000 individuals were released and the model stopped when at least 80% of all individuals sucessfully immigrated:  

<div class="code">

    r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average

</div>

setting the perception range to 10 pixel:

<div class="code">

    r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average perception=10

</div>

increasing the attraction to move towards patches to 10:

<div class="code">

    r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average multiplicator=10

</div>

output of each movement location for a defined step frequency. Here every 10th step is provided as output raster:

<div class="code">

    r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average out_freq=10

</div>

output of a raster which immigration counts:

<div class="code">

    r.pi.searchtime.pr input=landclass96 output=searchtime1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average out_immi=immi_counts

</div>

the previous examples assumed a homogeneous matrix, a heterogenous matrix can be included using a raster file which values are taken as costs for movement (0-100):

<div class="code">

    # it is assumed that our species is a forest species and cannot move
    # through water, hence a cost of 100, does not like urban areas
    # (class: 6, cost: 10) but can disperse through shrubland (class 4,
    # cost=1) better than through grassland (class 3, cost: 2):

    r.mapcalc "suit_raster = if(landclass96==5,1,if(landclass96 == 1, 10, if (landclass96==3,2, if(landclass96==4,1,if(landclass96==6,100)))))"
    r.pi.searchtime.pr input=landclass96 output=searchtime1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average suitability=suit_raster

</div>

## SEE ALSO

*[r.pi.searchtime](r.pi.searchtime.html), [r.pi.searchtime.mw](r.pi.searchtime.mw.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.searchtime.pr.md -->

## DESCRIPTION

Analysis of patch relevance to maintain the landscape connectivity using
individual-based dispersal model for connectivity analysis (time-based).

This modules provides information about the importance of single patches
for maintaining the connectivity of individual fragments derived of a
landcover classification. Unlike *r.pi.energy.pr* this module provides
information about the differences in time from emigration to
immigration. The individual based dispersal model results are based on
the step length and range, the perception distance and the attractivity
to move towards patches.

## NOTES

The suitability matrix impacts the step direction of individuals. If
individuals are moving beyond the mapset borders the indivuals are set
back to their original source patches.

## EXAMPLE

An example for the North Carolina sample dataset:

The patch relevance concerning connectivity are based on patches of the
*landclass96* raster class 5 amd the time (amount of steps) from
emigration to immigration is computed. The step length is set to 5
pixel, the output statistics are set to *average* time and *variance* of
searchtime. For each patch 1000 individuals were released and the model
stopped when at least 80% of all individuals sucessfully immigrated:  

```sh
r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average
```

setting the perception range to 10 pixel:

```sh
r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average perception=10
```

increasing the attraction to move towards patches to 10:

```sh
r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average multiplicator=10
```

output of each movement location for a defined step frequency. Here
every 10th step is provided as output raster:

```sh
r.pi.searchtime.pr input=landclass96 output=searchtime_iter1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average out_freq=10
```

output of a raster which immigration counts:

```sh
r.pi.searchtime.pr input=landclass96 output=searchtime1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average out_immi=immi_counts
```

the previous examples assumed a homogeneous matrix, a heterogenous
matrix can be included using a raster file which values are taken as
costs for movement (0-100):

```sh
# it is assumed that our species is a forest species and cannot move
# through water, hence a cost of 100, does not like urban areas
# (class: 6, cost: 10) but can disperse through shrubland (class 4,
# cost=1) better than through grassland (class 3, cost: 2):

r.mapcalc "suit_raster = if(landclass96==5,1,if(landclass96 == 1, 10, if (landclass96==3,2, if(landclass96==4,1,if(landclass96==6,100)))))"
r.pi.searchtime.pr input=landclass96 output=searchtime1 keyval=5 step_length=5 stats=average,variance percent=80 n=1000 dif_stats=average suitability=suit_raster
```

## SEE ALSO

*[r.pi.searchtime](r.pi.searchtime.md),
[r.pi.searchtime.mw](r.pi.searchtime.mw.md), [r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

