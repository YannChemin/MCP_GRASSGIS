# r.pi.energy

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.energy`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Individual-based dispersal model for connectivity 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| costmap |  |  |  |  | Name of the costmap |
| suitability |  |  |  |  | Name of the suitability raster with values from 0-100 |
| out_immi |  |  |  |  | Name of the optional raster file for patch immigrants count |
| immi_matrix |  |  |  |  | Name for immigrants matrix ASCII-file |
| mig_matrix |  |  |  |  | Name for migrants matrix ASCII-file |
| binary_matrix |  |  |  |  | Name for binary immigrants(migrants) matrix ASCII-file |
| threshold |  |  |  |  | Percentage of individuals which must have immigrated(migrated) |
| keyval |  |  |  |  | Category value of the patches |
| step_length |  |  |  |  | Length of a single step measured in pixels |
| step_range |  |  |  |  | Range to choose the next step direction from, in degrees |
| perception |  |  |  |  | Perception range |
| multiplicator |  |  |  |  | Attractivity of patches [1-inf] |
| n |  |  |  |  | Number of individuals |
| energy |  |  |  |  | Initial energy of the individuals |
| percent |  |  |  |  | Percentage of finished individuals desired before simulation ends |
| out_freq |  |  |  |  | Output an intermediate state of simulation each [out_freq] steps |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `main.c`: `main@22`
- `search.c`: `test_output@16`, `sort_frag@77`, `pick_dir@110`, `init_individuals@149`, `set_back@189`, `set_pixels@210`, `calculate_displacement@255`

## Documentation found in the project

<!-- source: r.pi.energy.html -->

## DESCRIPTION

Isolation or connectivity of singular patches of a defined landcover class using individual-based dispersal models. This function is based on a maximum amount of energy for each individuals dispersing through the landscape which is deminished by a fricition or cost map. Unlike the related function *r.pi.energy* does this function allows individuals to stay or move within a patch until the energy is depleted.

## NOTES

Amount of successful immigrants or emigrants are not taken individual into account which emigrated from and immigrated into the same patch (pseudo immigration).

The suitability matrix impacts the step direction, while the costmap relates to the depletion of assigned energy.

If individuals are moving beyond the mapset borders the indivuals are set back to their original source patches.

## EXAMPLE

An example for the North Carolina sample dataset: The amount of successful emigrants (\*\_emi), immigrants (\*\_imi), the percentage of immigrants per patch (\*\_imi_percent), the amount of lost indivuals (\*\_lost), the amount of migrants (\*\_mig), successful (\*\_mig_succ) and unsuccessful migrants (\_mig_unsucc) can be retrieved using this command:

<div class="code">

    r.pi.energy input=landclass96 output=energy1 keyval=5 n=1000 step_length=5 energy=10 percent=80

</div>

introducing costs for movement results in different immigration counts:

<div class="code">

    r.mapcalc "cost_raster = if(landclass96==5,1,if(landclass96 == 1, 10, if (landclass96==3,2, if(landclass96==4,1,if(landclass96==6,100)))))"
    r.pi.energy input=landclass96 output=energy1 keyval=5 n=1000 step_length=5 energy=10 percent=80 costmap=cost_raster

</div>

introducing a suitability for the movement:

<div class="code">

    # the suitability for the next step selection is defined as: class 5
    # and 3 (forest and grassland) have a high suitability, while shrubland
    # (class 4) only a moderate and water and developed areas (class 6 and 1)
    # have a very low suitability:

    r.mapcalc "suit_raster = if(landclass96==5,100,if(landclass96 == 3, 100, if (landclass96==1,1, if(landclass96==6,1,if(landclass96==4,50)))))"
    r.pi.energy input=landclass96 output=energyiter3 keyval=5 n=1000 step_length=5 energy=10 percent=80 suitability=suit_raster

</div>

further settings can be changed and information retrieved: setting the perception range to 10 pixel:

<div class="code">

    r.pi.energy input=landclass96 output=energyiter keyval=5 n=1000 step_length=5 energy=10 percent=80 perception=10

</div>

increasing the attraction to move towards patches to 10:

<div class="code">

    r.pi.energy input=landclass96 output=energyiter keyval=5 n=1000 step_length=5 energy=10 percent=80 stats=average multiplicator=10

</div>

output of each movement location for a defined step frequency. Here every 10th step is provided as output raster:

<div class="code">

    r.pi.energy input=landclass96 output=energyiter keyval=5 n=1000 step_length=5 energy=10 percent=80 stats=average out_freq=10

</div>

## SEE ALSO

*[r.pi.energy.pr](r.pi.energy.pr.html), [r.pi.energy](r.pi.energy.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.energy.md -->

## DESCRIPTION

Isolation or connectivity of singular patches of a defined landcover
class using individual-based dispersal models. This function is based on
a maximum amount of energy for each individuals dispersing through the
landscape which is deminished by a fricition or cost map. Unlike the
related function *r.pi.energy* does this function allows individuals to
stay or move within a patch until the energy is depleted.

## NOTES

Amount of successful immigrants or emigrants are not taken individual
into account which emigrated from and immigrated into the same patch
(pseudo immigration).

The suitability matrix impacts the step direction, while the costmap
relates to the depletion of assigned energy.

If individuals are moving beyond the mapset borders the indivuals are
set back to their original source patches.

## EXAMPLE

An example for the North Carolina sample dataset: The amount of
successful emigrants (\*\_emi), immigrants (\*\_imi), the percentage of
immigrants per patch (\*\_imi\_percent), the amount of lost indivuals
(\*\_lost), the amount of migrants (\*\_mig), successful (\*\_mig\_succ)
and unsuccessful migrants (\_mig\_unsucc) can be retrieved using this
command:

```sh
r.pi.energy input=landclass96 output=energy1 keyval=5 n=1000 step_length=5 energy=10 percent=80
```

introducing costs for movement results in different immigration counts:

```sh
r.mapcalc "cost_raster = if(landclass96==5,1,if(landclass96 == 1, 10, if (landclass96==3,2, if(landclass96==4,1,if(landclass96==6,100)))))"
r.pi.energy input=landclass96 output=energy1 keyval=5 n=1000 step_length=5 energy=10 percent=80 costmap=cost_raster
```

introducing a suitability for the movement:

```sh
# the suitability for the next step selection is defined as: class 5
# and 3 (forest and grassland) have a high suitability, while shrubland
# (class 4) only a moderate and water and developed areas (class 6 and 1)
# have a very low suitability:

r.mapcalc "suit_raster = if(landclass96==5,100,if(landclass96 == 3, 100, if (landclass96==1,1, if(landclass96==6,1,if(landclass96==4,50)))))"
r.pi.energy input=landclass96 output=energyiter3 keyval=5 n=1000 step_length=5 energy=10 percent=80 suitability=suit_raster
```

further settings can be changed and information retrieved: setting the
perception range to 10 pixel:

```sh
r.pi.energy input=landclass96 output=energyiter keyval=5 n=1000 step_length=5 energy=10 percent=80 perception=10
```

increasing the attraction to move towards patches to 10:

```sh
r.pi.energy input=landclass96 output=energyiter keyval=5 n=1000 step_length=5 energy=10 percent=80 stats=average multiplicator=10
```

output of each movement location for a defined step frequency. Here
every 10th step is provided as output raster:

```sh
r.pi.energy input=landclass96 output=energyiter keyval=5 n=1000 step_length=5 energy=10 percent=80 stats=average out_freq=10
```

## SEE ALSO

*[r.pi.energy.pr](r.pi.energy.pr.md), [r.pi.energy](r.pi.energy.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

