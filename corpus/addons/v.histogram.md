# v.histogram

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.histogram`
> **Language**: make, python. Entry point: `v.histogram.py`.
> **Status**: local source; not necessarily published online.

Draws the histogram of values in a vector attribute column

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| column |  | yes |  |  | Attribute column to create histogram from |
| plot_output |  | yes |  | - | Name for graphic output file for plot (extension decides format, - for screen) |
| bins | integer | no |  | 30 | Number of bins in histogram |

## Source map

- `v.histogram.py`: `main@51`

## Documentation found in the project

<!-- source: v.histogram.html -->

## DESCRIPTION

*v.histogram* draws a histogram of the values in a vector map attribute column. Users can use the **where** option to only select a subset of the attribute table and can determine the number of **bins** (bars) used for the histogram. The **plot_output** parameter determines whether the result is displayed on screen (default) or exported to a graphics file.

## NOTE

This is a quick and dirty solution using basic matplotlib. In future, this should be integrated into the g.gui, possibly together with the raster histogram tool.

## EXAMPLE

Show the histogram of median age values in the census block map:

<div class="code">

    v.histogram map=censusblk_swwake column=MEDIAN_AGE where="TOTAL_POP>0"

</div>

<img src="d_vect_colhist.png" data-border="1" />  
Histogram of median age values in census blocks

## AUTHOR

Moritz Lennert

<!-- source: v.histogram.md -->

## DESCRIPTION

*v.histogram* draws a histogram of the values in a vector map attribute
column. Users can use the **where** option to only select a subset of
the attribute table and can determine the number of **bins** (bars) used
for the histogram. The **plot\_output** parameter determines whether the
result is displayed on screen (default) or exported to a graphics file.

## NOTE

This is a quick and dirty solution using basic matplotlib. In future,
this should be integrated into the g.gui, possibly together with the
raster histogram tool.

## EXAMPLE

Show the histogram of median age values in the census block map:

```sh
v.histogram map=censusblk_swwake column=MEDIAN_AGE where="TOTAL_POP>0"
```

![image-alt](d_vect_colhist.png)  
Histogram of median age values in census blocks

## AUTHOR

Moritz Lennert

