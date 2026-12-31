# r.to.vect.lines

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.to.vect.lines`
> **Language**: make, python. Entry point: `r.to.vect.lines.py`.
> **Status**: local source; not necessarily published online.

Convert raster rows to vector lines.

## Interface (from parser directives / C definitions)

Flags:

- `-v` Sample vertically (default is to sample horizontally)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of input raster map |
| name | string | yes |  |  | Name for output vector map |
| skip | integer | no |  | 10 | Sample every Nth grid row |

## Source map

- `r.to.vect.lines.py`: `main@71`

## Documentation found in the project

<!-- source: r.to.vect.lines.html -->

## NOTES

Extracts rows from a raster map as 3D vector lines.

Reads a raster map, writes to a vector map.

Doesn't check if output map already exists. (fixme)

The category given to the line refers to the row number. (starting with category 0!)

Nulls within a row are skipped, so holes will be filled by a straight line. (fixme) Nulls at the ends of lines are not included in the output line.

Nulls are not handled very well and may sneak through as very negative numbers. (fixme)

## EXAMPLE

Display a wiggle plot in NVIZ:  
(Spearfish dataset)

<div class="code">

    g.region raster=elevation.dem
    r.to.vect.lines.py in=elevation.dem out=wiggle_lines
    eval `v.info -g wiggle_lines`
    r.mapcalc "floor = $bottom"
    nviz elev=floor vector=wiggle_lines

    # alternative
    m.nviz.image elevation_map=floor vline=wiggle_lines resolution_fine=1 \
      zexag=20 out=wiggle.png perspective=5

</div>

![r.to.vect.lines example](r_to_vect_lines_example.png)

## SEE ALSO

*[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html), [v.in.lines](https://grass.osgeo.org/grass-stable/manuals/v.in.lines.html)*

## AUTHOR

Hamish Bowman  
*Dept. of Geology  
University of Otago  
Dunedin, New Zealand*

<!-- source: r.to.vect.lines.md -->

## NOTES

Extracts rows from a raster map as 3D vector lines.

Reads a raster map, writes to a vector map.

Doesn't check if output map already exists. (fixme)

The category given to the line refers to the row number. (starting with
category 0\!)

Nulls within a row are skipped, so holes will be filled by a straight
line. (fixme) Nulls at the ends of lines are not included in the output
line.

Nulls are not handled very well and may sneak through as very negative
numbers. (fixme)

## EXAMPLE

Display a wiggle plot in NVIZ:  
(Spearfish dataset)

```sh
g.region raster=elevation.dem
r.to.vect.lines.py in=elevation.dem out=wiggle_lines
eval `v.info -g wiggle_lines`
r.mapcalc "floor = $bottom"
nviz elev=floor vector=wiggle_lines

# alternative
m.nviz.image elevation_map=floor vline=wiggle_lines resolution_fine=1 \
  zexag=20 out=wiggle.png perspective=5
```

![image-alt](r_to_vect_lines_example.png)

## SEE ALSO

*[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html),
[v.in.lines](https://grass.osgeo.org/grass-stable/manuals/v.in.lines.html)*

## AUTHOR

Hamish Bowman  
*Dept. of Geology  
University of Otago  
Dunedin, New Zealand*

