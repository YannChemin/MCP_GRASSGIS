# v.greedycolors

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.greedycolors`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Create greedy colors for vector areas.

## Source map

- `main.c`: `cmp_an@32`, `cmp_int@64`, `first_available_clr@75`, `main@109`
- `prb.c`: `prb_find@62`, `prb_probe@85`, `prb_insert@227`, `prb_replace@238`, `prb_delete@255`, `prb_delete_first@490`, `prb_t_init@719`, `prb_t_first@728`, `prb_t_last@746`, `prb_t_find@766`, `prb_t_copy@821`, `prb_t_next@834`, `prb_t_prev@860`, `prb_t_cur@884`, `prb_t_replace@894`, `prb_destroy@1024`, `prb_malloc@1051`, `prb_free@1059`

## Documentation found in the project

<!-- source: v.greedycolors.html -->

## DESCRIPTION

*v.greedycolors* assigns numbers to areas such that no two adjacent areas have the same number. At the same time, it tries to use as few numbers as possible. The numbers are stored in the attribute table, by default in the column "greedyclr" which is created if not existing. These numbers can then be used to assign RGB colors in a new column to be used with e.g. *d.vect* .

*v.greedycolors* works best if areas have unique categories. If multiple areas have the same category, the corresponding network of neighboring areas can become fairly complex, resulting in a larger number of greedy colors. If the purpose is to assign different colors to neighboring areas, irrespective of their category values, unique category values need to be assigned first, e.g. to a new layer with *[v.category](v.category)*.

There is always at least one optimal solution for greedy colors, using as few colors as possible. However, it is usually computationally intensive and not practical to search for an optimal solution. Therefore a good solution is aproximated by ordering the areas first, before assigning greedy colors. Here, the areas with the least neighbors are processed first.

## EXAMPLE

Assigning greedy colors to county boundaries in the North Carolina sample dataset:

Make a copy of the data:

<div class="code">

    g.copy vect=boundary_county,my_boundary_county

</div>

Greedy colors

<div class="code">

    v.greedycolors map=my_boundary_county

</div>

Check number and frequency of greedy colors

<div class="code">

    db.select sql="select greedyclr,count(greedyclr) from my_boundary_county group by greedyclr"

</div>

gives

<div class="code">

    greedyclr|count(greedyclr)
    1|262
    2|351
    3|302
    4|11

</div>

four different colors were needed such that no two adjacent areas have the same color

Assign RGB colors:

<div class="code">

    v.db.addcolumn map=my_boundary_county column="GRASSRGB varchar(11)"

    v.db.update map=my_boundary_county column=GRASSRGB value="127:201:127" where="greedyclr = 1"
    v.db.update map=my_boundary_county column=GRASSRGB value="190:174:212" where="greedyclr = 2"
    v.db.update map=my_boundary_county column=GRASSRGB value="253:192:134" where="greedyclr = 3"
    v.db.update map=my_boundary_county column=GRASSRGB value="255:255:153" where="greedyclr = 4"

</div>

## SEE ALSO

*[v.colors](v.colors.html), [v.category](v.category.html)*

## AUTHOR

Markus Metz, mundialis, Germany

<!-- source: v.greedycolors.md -->

## DESCRIPTION

*v.greedycolors* assigns numbers to areas such that no two adjacent
areas have the same number. At the same time, it tries to use as few
numbers as possible. The numbers are stored in the attribute table, by
default in the column "greedyclr" which is created if not existing.
These numbers can then be used to assign RGB colors in a new column to
be used with e.g. *d.vect* .

*v.greedycolors* works best if areas have unique categories. If multiple
areas have the same category, the corresponding network of neighboring
areas can become fairly complex, resulting in a larger number of greedy
colors. If the purpose is to assign different colors to neighboring
areas, irrespective of their category values, unique category values
need to be assigned first, e.g. to a new layer with
*[v.category](v.category)*.

There is always at least one optimal solution for greedy colors, using
as few colors as possible. However, it is usually computationally
intensive and not practical to search for an optimal solution. Therefore
a good solution is aproximated by ordering the areas first, before
assigning greedy colors. Here, the areas with the least neighbors are
processed first.

## EXAMPLE

Assigning greedy colors to county boundaries in the North Carolina
sample dataset:

Make a copy of the data:

```sh
g.copy vect=boundary_county,my_boundary_county
```

Greedy colors

```sh
v.greedycolors map=my_boundary_county
```

Check number and frequency of greedy colors

```sh
db.select sql="select greedyclr,count(greedyclr) from my_boundary_county group by greedyclr"
```

gives

```text
greedyclr|count(greedyclr)
1|262
2|351
3|302
4|11
```

four different colors were needed such that no two adjacent areas have
the same color

Assign RGB colors:

```sh
v.db.addcolumn map=my_boundary_county column="GRASSRGB varchar(11)"

v.db.update map=my_boundary_county column=GRASSRGB value="127:201:127" where="greedyclr = 1"
v.db.update map=my_boundary_county column=GRASSRGB value="190:174:212" where="greedyclr = 2"
v.db.update map=my_boundary_county column=GRASSRGB value="253:192:134" where="greedyclr = 3"
v.db.update map=my_boundary_county column=GRASSRGB value="255:255:153" where="greedyclr = 4"
```

## SEE ALSO

*[v.colors](v.colors.md), [v.category](v.category.md)*

## AUTHOR

Markus Metz, mundialis, Germany

