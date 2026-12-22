# v.random.strat.sampling

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.random.strat.sampling`
> **Language**: make, python. Entry point: `v.random.strat.sampling.py`.
> **Status**: local source; not necessarily published online.

sample data

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| npoints | integer | yes |  | 100 | Number of points to be created for each class |
| intcolumn |  | no |  |  | Name of column to create new integer class information |

## Source map

- `v.random.strat.sampling.py`: `cleanup@54`, `main@68`

## Documentation found in the project

<!-- source: v.random.strat.sampling.html -->

## DESCRIPTION

*v.random.strat.sampling* allows to sample training data in a stratified way. The number of points is the amount of vector sample points to be created for each class.

The module can deal with both numeric and text columns.

## EXAMPLE

In this example we sample points from the North Carolina (USA) urban area map (from North Carolina sample dataset):

<div class="code">

    g.region vector=urbanarea -p

    # show different attributes
    v.db.select urbanarea_sampled_strat column=UA_TYPE -c | sort -u
    UA
    UC

    # sample points randomly but stratified by the two classes from the vector areas
    v.random.strat.sampling input=urbanarea column=UA_TYPE output=urbanarea_sampled_strat npoints=50

    # new point map: show the attributes of the 50 UA  + 50 UC points
    v.db.select urbanarea_sampled_strat

    v.info -t urbanarea_sampled_strat
    nodes=0
    points=100
    lines=0
    boundaries=0
    centroids=0
    areas=0
    islands=0
    primitives=100
    map3d=0

</div>

<div align="center" style="margin: 10px">

[<img src="v_random_strat_sampling.png" data-border="1" width="600" height="225" alt="v.random.strat.sampling example" />](v_random_strat_sampling.png)  
*Figure: 50 sample points per class (stratified sampling on NC urban area map)*

</div>

## SEE ALSO

*[v.random](https://grass.osgeo.org/grass-stable/manuals/v.random.html), [r.sample.category](r.sample.category.html) (Addon)*

## AUTHORS

Hajar Benelcadi and Anika Bettge (main development), [mundialis](https://www.mundialis.de/), Germany

<!-- source: v.random.strat.sampling.md -->

## DESCRIPTION

*v.random.strat.sampling* allows to sample training data in a stratified
way. The number of points is the amount of vector sample points to be
created for each class.

The module can deal with both numeric and text columns.

## EXAMPLE

In this example we sample points from the North Carolina (USA) urban
area map (from North Carolina sample dataset):

```sh
g.region vector=urbanarea -p

# show different attributes
v.db.select urbanarea_sampled_strat column=UA_TYPE -c | sort -u
UA
UC

# sample points randomly but stratified by the two classes from the vector areas
v.random.strat.sampling input=urbanarea column=UA_TYPE output=urbanarea_sampled_strat npoints=50

# new point map: show the attributes of the 50 UA  + 50 UC points
v.db.select urbanarea_sampled_strat

v.info -t urbanarea_sampled_strat
nodes=0
points=100
lines=0
boundaries=0
centroids=0
areas=0
islands=0
primitives=100
map3d=0
```

[![image-alt](v_random_strat_sampling.png)](v_random_strat_sampling.png)  
*Figure: 50 sample points per class (stratified sampling on NC urban
area map)*

## SEE ALSO

*[v.random](https://grass.osgeo.org/grass-stable/manuals/v.random.html),
[r.sample.category](r.sample.category.md) (Addon)*

## AUTHORS

Hajar Benelcadi and Anika Bettge (main development),
[mundialis](https://www.mundialis.de/), Germany

