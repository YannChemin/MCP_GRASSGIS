# v.disaggregate.population

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.disaggregate.population`
> **Language**: make, python. Entry point: `v.disaggregate.population.py`.
> **Status**: local source; not necessarily published online.

Disaggregates population based on vector admin areas, vector urban areas and a high resolution population raster data.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| population_vector | string | yes | no |  | Vector map containing population to be disaggregated in a column |
| population_column | string | no | no |  | Column of input vector map with population information |
| population_raster | string | yes | no |  | High resolution population raster map |
| output | string | yes | no |  | Name of output raster map |
| urban_vector | string | yes | no |  | Vector containing urban areas (all other areas must be nodata) |

## Source map

- `v.disaggregate.population.py`: `cleanup@78`, `main@91`

## Documentation found in the project

<!-- source: v.disaggregate.population.html -->

## DESCRIPTION

*v.disaggregate.population* disaggregates population data from a administrative boundary vector with population information onto a high-res raster with estimated local population. A urban area vector is used to close small gaps in the population raster in high density urban areas.

## EXAMPLE

<div class="code">

    v.disaggregate.population population_vector=admin_areas population_column=POP_2020 population_raster=pop_raster_2020 urban_vector=urban_areas output=pop_raster_2020_disaggregated

</div>

## SEE ALSO

*[r.grow](https://grass.osgeo.org/grass-stable/manuals/r.grow.html), [v.area.weigh](v.area.weigh.html) (addon)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: v.disaggregate.population.md -->

## DESCRIPTION

*v.disaggregate.population* disaggregates population data from a
administrative boundary vector with population information onto a
high-res raster with estimated local population. A urban area vector is
used to close small gaps in the population raster in high density urban
areas.

## EXAMPLE

```sh
v.disaggregate.population population_vector=admin_areas population_column=POP_2020 population_raster=pop_raster_2020 urban_vector=urban_areas output=pop_raster_2020_disaggregated
```

## SEE ALSO

*[r.grow](https://grass.osgeo.org/grass-stable/manuals/r.grow.html),
[v.area.weigh](v.area.weigh.md) (addon)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

