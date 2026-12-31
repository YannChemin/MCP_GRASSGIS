# v.sort.points

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.sort.points`
> **Language**: make, python. Entry point: `v.sort.points.py`.
> **Status**: local source; not necessarily published online.

Sorts a vector point map according to a numeric column

## Interface (from parser directives / C definitions)

Flags:

- `-r` do not reverse sort

## Source map

- `v.sort.points.py`: `num@45`, `main@55`

## Documentation found in the project

<!-- source: v.sort.points.html -->

## DESCRIPTION

*v.sort.points* takes an **input** point vector map, sorts the points by the values in the sort **column** and then writes the result to the **output** map.

This is useful to display symbols in sizes proportionate to that same column without having big symbols hide small symbols.

By setting the **r** flag, the user can also chose to reverse the sorting order putting points with the highest value in front.

## EXAMPLE

<div class="code">

    d.vect -r map=schools_wake@PERMANENT type=point,line,boundary,area,face width=1 icon=basic/circle size=1 size_column=CAPACITYTO
    v.sort.points input=schools_wake output=sorted_schools column=CAPACITYTO
    d.vect -r map=sorted_schools@user1 type=point,line,boundary,area,face width=1 icon=basic/circle size=1 size_column=CAPACITYTO

</div>

## AUTHOR

Moritz Lennert

<!-- source: v.sort.points.md -->

## DESCRIPTION

*v.sort.points* takes an **input** point vector map, sorts the points by
the values in the sort **column** and then writes the result to the
**output** map.

This is useful to display symbols in sizes proportionate to that same
column without having big symbols hide small symbols.

By setting the **r** flag, the user can also chose to reverse the
sorting order putting points with the highest value in front.

## EXAMPLE

```sh
d.vect -r map=schools_wake@PERMANENT type=point,line,boundary,area,face width=1 icon=basic/circle size=1 size_column=CAPACITYTO
v.sort.points input=schools_wake output=sorted_schools column=CAPACITYTO
d.vect -r map=sorted_schools@user1 type=point,line,boundary,area,face width=1 icon=basic/circle size=1 size_column=CAPACITYTO
```

## AUTHOR

Moritz Lennert

