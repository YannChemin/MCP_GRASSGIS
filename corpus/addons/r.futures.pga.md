# r.futures.pga

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.futures/r.futures.pga`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

If not specified, the raster specified in subregions parameter is 

**Label**: Raster map of subregions used with potential file

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| n_dev_neighbourhood |  |  |  |  | Size of square used to recalculate development pressure |
| development_pressure_approach |  |  |  | gravity | Approaches to derive development pressure |
| gamma |  |  |  |  | Influence of distance between neighboring cells |
| devpot_params |  |  |  |  | Each line should contain region ID followed |
| num_neighbors |  |  |  | 4 | The number of neighbors to be used for patch generation (4 or 8) |
| discount_factor |  |  |  |  | Discount factor of patch size |
| seed_search |  |  |  | probability | The way location of a seed is determined (1: uniform distribution  |
| compactness_mean |  |  |  |  | Mean value of patch compactness to control patch shapes |
| compactness_range |  |  |  |  | Range of patch compactness to control patch shapes |
| potential_weight |  |  |  |  | Values need to be between -1 and 1, where negative locally reduces |
| incentive_power |  |  |  | 1 | Values > 1 encourage infill, < 1 urban sprawl |
| random_seed |  |  |  |  | The same seed can be used to obtain same results |
| memory |  |  |  |  | Memory in GB |

## Source map

- `devpressure.c`: `initialize_devpressure_matrix@121`
- `inputs.c`: `estimate_undev_size@32`, `initialize_incentive@67`
- `keyvalue.c`: `KeyValueIntInt_create@27`, `KeyValueIntInt_set@43`, `KeyValueIntInt_find@84`, `KeyValueIntInt_free@105`
- `main.c`: `main@136`
- `output.c`: `create_timestamp@27`, `name_for_step@59`
- `patch.c`: `sort_neighbours@29`, `get_alpha@50`, `get_patch_size@66`
- `simulation.c`: `find_probable_seed@42`
- `utils.c`: `get_distance@25`, `get_idx_from_xy@36`, `get_xy_from_idx@48`

## Documentation found in the project

<!-- source: r.futures.pga.html -->

## DESCRIPTION

Module *r.futures.pga* is part of [FUTURES](r.futures.html) land change model. This module uses stochastic Patch-Growing Algorithm (PGA) and a combination of field-based and object-based representations to simulate land changes. PGA simulates undeveloped to developed land change by iterative site selection and a contextually aware region growing mechanism. Simulations of change at each time step feed development pressure back to the POTENTIAL submodel, influencing site suitability for the next step.

### Patch growing

Patches are constructed in three steps. First, a potential seed is randomly selected from available cells. In case **seed_search** is *probability*, the probability value (based on POTENTIAL) of the seed is tested using Monte Carlo approach, and if it doesn't survive, new potential seed is selected and tested. Second, using a 4- or 8-neighbor (see **num_neighbors**) search rule PGA grows the patch. PGA decides on the suitability of contiguous cells based on their underlying development potential and distance to the seed adjusted by compactness parameter given in **compactness_mean** and **compactness_range**. The size of the patch is determined by randomly selecting a patch size from **patch sizes** file and multiplied by **discount_factor**. To find optimal values for patch sizes and compactness, use module *[r.futures.calib](r.futures.calib.html)*. Once a cell is converted, it remains developed. PGA continues to grow patches until the per capita land demand is satisfied.

### Development pressure

Development pressure is a dynamic spatial variable derived from the patch-building process of PGA and associated with the POTENTIAL submodel. At each time step, PGA updates the POTENTIAL probability surface based on land change, and the new development pressure then affects future land change. The initial development pressure is computed using module *[r.futures.devpressure](r.futures.devpressure.html)*. The same input parameters of this module (**gamma**, **scaling factor** and **n_dev_neighbourhood**) are then used as input for *[r.futures.pga](r.futures.pga.html)*.

### Scenarios

Scenarios involving policies that encourage infill versus sprawl can be explored using the **incentive_power** parameter, which uses a power function to transform the probability in POTENTIAL.

![](incentive.png)

Figure: Transforming development potential surface using incentive tables with different power functions.

![](r_futures_scenario_infill.png) ![](r_futures_scenario_status_quo.png) ![](r_futures_scenario_sprawl.png)

Figure: Effect of incentive table on development probability: infill (left), status quo (middle), sprawl (right) scenario.

Additionally, parameter **potential_weight** (raster map from -1 to 1) enables to include policies (such as new regulations or fees) which limit or encourage development in certain areas. Where **potential_weight** values are lower than 0, the probability surface is simply multiplied by the values, which results in decreased site suitability. Similarly, values greater than 0 result in increased site suitability. The probability surface is transformed from initial probability *p* with value *w* to p + w - p \* w.

### Output

After the simulation ends, raster specified in parameter **output** is written. If optional parameter **output_series** is specified, additional output is a series of raster maps for each step. Cells with value 0 represents the initial development, values \>= 1 then represent the step in which the cell was developed. Undeveloped cells have value -1.

![](r_futures.png)

Figure: Output map of developed areas

![](r_futures_detail.png)

Figure: Detail of output map

## EXAMPLE

<div class="code">

    r.futures.pga -s developed=lc96 predictors=d2urbkm,d2intkm,d2rdskm,slope \
      demand=demand.txt devpot_params=devpotParams.csv discount_factor=0.6 \
      compactness_mean=0.4 compactness_range=0.08 num_neighbors=4 seed_search=probability \
      patch_sizes=patch_sizes.txt development_pressure=gdp n_dev_neighbourhood=10 \
      development_pressure_approach=gravity gamma=2 scaling_factor=1 \
      subregions=subregions incentive_power=2 \
      potential_weight=weight_1 output=final_results output_series=development

</div>

## REFERENCES

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B., Cunniffe, N. J., & Shoemaker, D. A. (2013). [FUTURES: Multilevel Simulations of Emerging Urban-Rural Landscape Structure Using a Stochastic Patch-Growing Algorithm](https://doi.org/10.1080/00045608.2012.707591). Annals of the Association of American Geographers, 103(4), 785-807.
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K. (2015). [Simulating urbanization scenarios reveals tradeoffs between conservation planning strategies](https://doi.org/10.1016/j.landurbplan.2014.11.011). Landscape and Urban Planning, 136, 28-39.

## SEE ALSO

[FUTURES](r.futures.html), *[r.futures.devpressure](r.futures.devpressure.html)*, *[r.futures.calib](r.futures.calib.html)*, *[r.futures.demand](r.futures.demand.html)*, *[r.futures.potential](r.futures.potential.html)*, *[r.futures.parallelpga](r.futures.parallelpga.html)*, *[r.sample.category](r.sample.category.html)*

## AUTHORS

*Corresponding author:*  
Ross K. Meentemeyer, rkmeente ncsu edu, [Center for Geospatial Analytics, NCSU](https://geospatial.ncsu.edu/)

*Original standalone version:*  
Ross K. Meentemeyer \*  
Wenwu Tang \*  
Monica A. Dorning \*  
John B. Vogler \*  
Nik J. Cunniffe \*  
Douglas A. Shoemaker \*  
Jennifer A. Koch \*\*  
  
\* Department of Geography and Earth Sciences, UNC Charlotte  
\*\* [Center for Geospatial Analytics, NCSU](https://geospatial.ncsu.edu/)  

*Port to GRASS GIS and GRASS-specific additions:*  
Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)  
Vaclav Petras, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.futures.pga.md -->

## DESCRIPTION

Module *r.futures.pga* is part of [FUTURES](r.futures.md) land change
model. This module uses stochastic Patch-Growing Algorithm (PGA) and a
combination of field-based and object-based representations to simulate
land changes. PGA simulates undeveloped to developed land change by
iterative site selection and a contextually aware region growing
mechanism. Simulations of change at each time step feed development
pressure back to the POTENTIAL submodel, influencing site suitability
for the next step.

### Patch growing

Patches are constructed in three steps. First, a potential seed is
randomly selected from available cells. In case **seed\_search** is
*probability*, the probability value (based on POTENTIAL) of the seed is
tested using Monte Carlo approach, and if it doesn't survive, new
potential seed is selected and tested. Second, using a 4- or 8-neighbor
(see **num\_neighbors**) search rule PGA grows the patch. PGA decides on
the suitability of contiguous cells based on their underlying
development potential and distance to the seed adjusted by compactness
parameter given in **compactness\_mean** and **compactness\_range**. The
size of the patch is determined by randomly selecting a patch size from
**patch sizes** file and multiplied by **discount\_factor**. To find
optimal values for patch sizes and compactness, use module
*[r.futures.calib](r.futures.calib.md)*. Once a cell is converted, it
remains developed. PGA continues to grow patches until the per capita
land demand is satisfied.

### Development pressure

Development pressure is a dynamic spatial variable derived from the
patch-building process of PGA and associated with the POTENTIAL
submodel. At each time step, PGA updates the POTENTIAL probability
surface based on land change, and the new development pressure then
affects future land change. The initial development pressure is computed
using module *[r.futures.devpressure](r.futures.devpressure.md)*. The
same input parameters of this module (**gamma**, **scaling factor** and
**n\_dev\_neighbourhood**) are then used as input for
*[r.futures.pga](r.futures.pga.md)*.

### Scenarios

Scenarios involving policies that encourage infill versus sprawl can be
explored using the **incentive\_power** parameter, which uses a power
function to transform the probability in POTENTIAL.

![image-alt](incentive.png)

Figure: Transforming development potential surface using incentive
tables with different power functions.

![image-alt](r_futures_scenario_infill.png)
![image-alt](r_futures_scenario_status_quo.png)
![image-alt](r_futures_scenario_sprawl.png)

Figure: Effect of incentive table on development probability: infill
(left), status quo (middle), sprawl (right) scenario.

Additionally, parameter **potential\_weight** (raster map from -1 to 1)
enables to include policies (such as new regulations or fees) which
limit or encourage development in certain areas. Where
**potential\_weight** values are lower than 0, the probability surface
is simply multiplied by the values, which results in decreased site
suitability. Similarly, values greater than 0 result in increased site
suitability. The probability surface is transformed from initial
probability *p* with value *w* to p + w - p \* w.

### Output

After the simulation ends, raster specified in parameter **output** is
written. If optional parameter **output\_series** is specified,
additional output is a series of raster maps for each step. Cells with
value 0 represents the initial development, values \>= 1 then represent
the step in which the cell was developed. Undeveloped cells have value
-1.

![image-alt](r_futures.png)

Figure: Output map of developed areas

![image-alt](r_futures_detail.png)

Figure: Detail of output map

## EXAMPLE

```sh
r.futures.pga -s developed=lc96 predictors=d2urbkm,d2intkm,d2rdskm,slope \
  demand=demand.txt devpot_params=devpotParams.csv discount_factor=0.6 \
  compactness_mean=0.4 compactness_range=0.08 num_neighbors=4 seed_search=probability \
  patch_sizes=patch_sizes.txt development_pressure=gdp n_dev_neighbourhood=10 \
  development_pressure_approach=gravity gamma=2 scaling_factor=1 \
  subregions=subregions incentive_power=2 \
  potential_weight=weight_1 output=final_results output_series=development
```

## REFERENCES

- Meentemeyer, R. K., Tang, W., Dorning, M. A., Vogler, J. B.,
    Cunniffe, N. J., & Shoemaker, D. A. (2013). [FUTURES: Multilevel
    Simulations of Emerging Urban-Rural Landscape Structure Using a
    Stochastic Patch-Growing
    Algorithm](https://doi.org/10.1080/00045608.2012.707591). Annals of
    the Association of American Geographers, 103(4), 785-807.
- Dorning, M. A., Koch, J., Shoemaker, D. A., & Meentemeyer, R. K.
    (2015). [Simulating urbanization scenarios reveals tradeoffs between
    conservation planning
    strategies](https://doi.org/10.1016/j.landurbplan.2014.11.011).
    Landscape and Urban Planning, 136, 28-39.

## SEE ALSO

[FUTURES](r.futures.md),
*[r.futures.devpressure](r.futures.devpressure.md)*,
*[r.futures.calib](r.futures.calib.md)*,
*[r.futures.demand](r.futures.demand.md)*,
*[r.futures.potential](r.futures.potential.md)*,
*[r.futures.parallelpga](r.futures.parallelpga.md)*,
*[r.sample.category](r.sample.category.md)*

## AUTHORS

*Corresponding author:*  
Ross K. Meentemeyer, rkmeente ncsu edu, [Center for Geospatial
Analytics, NCSU](https://geospatial.ncsu.edu/)

*Original standalone version:*  
Ross K. Meentemeyer \*  
Wenwu Tang \*  
Monica A. Dorning \*  
John B. Vogler \*  
Nik J. Cunniffe \*  
Douglas A. Shoemaker \*  
Jennifer A. Koch \*\*  
  
\* Department of Geography and Earth Sciences, UNC Charlotte  
\*\* [Center for Geospatial Analytics,
NCSU](https://geospatial.ncsu.edu/)  

*Port to GRASS GIS and GRASS-specific additions:*  
Anna Petrasova, [NCSU
GeoForAll](https://geospatial.ncsu.edu/geoforall/)  
Vaclav Petras, [NCSU
GeoForAll](https://geospatial.ncsu.edu/geoforall/)

