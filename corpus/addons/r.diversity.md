# r.diversity

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.diversity`
> **Language**: make, python. Entry point: `r.diversity.py`.
> **Status**: local source; not necessarily published online.

Calculate diversity indices based on a moving window using r.li packages

## Interface (from parser directives / C definitions)

Flags:

- `-t` Preserve configuration files

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of input raster map |
| name | string | yes |  |  | Prefix for output raster map(s) |
| alpha value for Renyi entropy | double | no | yes |  | Order of generalized entropy (> 0.0; undefined for 1.0) |
| moving window | integer | no | yes | 3 | Size of processing window (odd number only) |
| method | string | no | yes | simpson,shannon,pielou,renyi | Name of methods to use |
| exclude method | string | no | yes |  | Exclude methods |

## Source map

- `r.diversity.py`: `main@87`, `calculateM@159`, `calculateE@187`, `checkAlpha@219`, `createConfFile@232`, `checkValues@260`, `removeConfFile@289`

## Documentation found in the project

<!-- source: r.diversity.html -->

## DESCRIPTION

*r.diversity* calculates selected diversity indices by calling various *r.li* commands.

This script uses the Pielou, Renyi, Shannon and Simpson indices. The output is a map for each index.

## NOTES

The user does not need to create a "conf" file with *r.li.setup* because this file will be created automatically by the script.  
In **size** option it is possible use more values: the user can set more values with comma (,) and a range with minus (-).  
If you calculate Renyi entropy remember to add the **alpha** option. Alpha option support single and multi values but not a range.  
If the input raster contains NULL value cells, *r.diversity* returns -1 for these cells.  
If the user wants to keep NULL values instead, run subsequently on the resulting map:  

<div class="code">

    r.null map=my_map setnull=-1

</div>

## EXAMPLES

To calculate the set of indices from a NDVI map, with a moving window of 3 x 3 pixel, run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity alpha=0.5

</div>

To calculate the set of indices from a NDVI map, with a moving window of 7 x 7 pixel, run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity alpha=0.5 size=7

</div>

To calculate only Pielou and Simpson indices from a NDVI map, with several moving window (3 x 3, 5 x 5, 7 x 7, 9 x 9), run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity size=3-9 method=pielou,simpson

</div>

To calculate all methods excluding Pielou from a NDVI map, with two moving window (3 x 3, 9 x 9), run:

<div class="code">

    r.diversity input=ndvi_map prefix=diversity size=3,9 exclude=pielou alpha=3

</div>

## SEE ALSO

*[r.li](https://grass.osgeo.org/grass-stable/manuals/r.li.html), [r.li.pielou](https://grass.osgeo.org/grass-stable/manuals/r.li.pielou.html), [r.li.renyi](https://grass.osgeo.org/grass-stable/manuals/r.li.renyi.html), [r.li.shannon](https://grass.osgeo.org/grass-stable/manuals/r.li.shannon.html), [r.li.simpson](https://grass.osgeo.org/grass-stable/manuals/r.li.simpson.html)*

## AUTHORS

Luca Delucchi and Duccio Rocchini, Fondazione E. Mach (Italy)

<!-- source: r.diversity.md -->

## DESCRIPTION

*r.diversity* calculates selected diversity indices by calling various
*r.li* commands.

This script uses the Pielou, Renyi, Shannon and Simpson indices. The
output is a map for each index.

## NOTES

The user does not need to create a "conf" file with *r.li.setup* because
this file will be created automatically by the script.  
In **size** option it is possible use more values: the user can set more
values with comma (,) and a range with minus (-).  
If you calculate Renyi entropy remember to add the **alpha** option.
Alpha option support single and multi values but not a range.  
If the input raster contains NULL value cells, *r.diversity* returns -1
for these cells.  
If the user wants to keep NULL values instead, run subsequently on the
resulting map:  

```sh
r.null map=my_map setnull=-1
```

## EXAMPLES

To calculate the set of indices from a NDVI map, with a moving window of
3 x 3 pixel, run:

```sh
r.diversity input=ndvi_map prefix=diversity alpha=0.5
```

To calculate the set of indices from a NDVI map, with a moving window of
7 x 7 pixel, run:

```sh
r.diversity input=ndvi_map prefix=diversity alpha=0.5 size=7
```

To calculate only Pielou and Simpson indices from a NDVI map, with
several moving window (3 x 3, 5 x 5, 7 x 7, 9 x 9), run:

```sh
r.diversity input=ndvi_map prefix=diversity size=3-9 method=pielou,simpson
```

To calculate all methods excluding Pielou from a NDVI map, with two
moving window (3 x 3, 9 x 9), run:

```sh
r.diversity input=ndvi_map prefix=diversity size=3,9 exclude=pielou alpha=3
```

## SEE ALSO

*[r.li](https://grass.osgeo.org/grass-stable/manuals/r.li.html),
[r.li.pielou](https://grass.osgeo.org/grass-stable/manuals/r.li.pielou.html),
[r.li.renyi](https://grass.osgeo.org/grass-stable/manuals/r.li.renyi.html),
[r.li.shannon](https://grass.osgeo.org/grass-stable/manuals/r.li.shannon.html),
[r.li.simpson](https://grass.osgeo.org/grass-stable/manuals/r.li.simpson.html)*

## AUTHORS

Luca Delucchi and Duccio Rocchini, Fondazione E. Mach (Italy)

