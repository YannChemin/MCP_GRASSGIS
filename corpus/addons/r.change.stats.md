# r.change.stats

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.change.stats`
> **Language**: make, python, shell. Entry point: `r.change.stats.py`.
> **Status**: local source; not necessarily published online.

Computes the pixelwise change from two input classifications. Optionally outputs spatial statistics of class changes calculated with r.stats.

## Interface (from parser directives / C definitions)

Flags:

- `-f` Filter change detection product using a mode filter of size window_size
- `-c` Compute spatial statistics of class changes, optionally save them as a .csv-file
- `-l` Use raster labels for change detection statistics

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | yes |  | Change will be computed from input map 1 to input map 2 |
| name | string | yes | no |  | Name for output raster map |
| window_size | integer | no | no |  | -f flag must be set |
| csv_path | string | no | no |  | -c flag must be set |
| ignore_value | integer | no | no |  | All changes to or from this value will be assigned the same value and visualised in white. useful for e.g. cloud masking |

## Source map

- `r.change.stats.py`: `cleanup@111`, `reclassify@119`, `main@130`

## Documentation found in the project

<!-- source: r.change.stats.html -->

## DESCRIPTION

*r.change.stats* is a GRASS GIS addon Python script to calculate changes between two discrete raster maps, e.g. landcover classifications. It takes only exactly two raster maps and calculates the change detection based on the current region. The change map can be smoothened using a mode filter by applying the **-f** flag and **window_size** parameter. The output map contains category values for each combination of change (from class X to class Y), which is indicated in the category labels. If the **-l**flag is set, the category labels from the input raster maps are used to describe the change in the output category labels. If the **-c**flag is set, area statistics (in percentage of covered area) are written to stdout or to a .csv file if indicated in the parameter **csv_path**.

## EXAMPLE

<div class="code">

    r.change.stats input=classification_2016,classification_2020 output=change_2016_2020
    # Computes a change map between both classifications, the resulting change map will be labelled according to input raster category values, e.g.
    # 1002  Change from 20 to 10
    # 1003  Change from 30 to 10
    # ...

    r.change.stats -flc input=classification_2016,classification_2020 output=change_2016_2020 window_size=9 csv_path=statistics.csv
    # Computes a change map between both classifications, applies a mode fui the result, and saves area statistics of changed areas in a .csv file.
    # Both resulting map and statistics are labelled according to labels of the input rasters, e.g.
    # 1002 Change from low vegetation to forest 1.45%
    # 1003 Change from water to forest 0.00%
    # ...

</div>

## SEE ALSO

*[r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html), [r.change.info](r.change.info.html) (addon)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.change.stats.md -->

## DESCRIPTION

*r.change.stats* is a GRASS GIS addon Python script to calculate changes
between two discrete raster maps, e.g. landcover classifications. It
takes only exactly two raster maps and calculates the change detection
based on the current region. The change map can be smoothened using a
mode filter by applying the **-f** flag and **window_size** parameter.
The output map contains category values for each combination of change
(from class X to class Y), which is indicated in the category labels. If
the **-l**flag is set, the category labels from the input raster maps
are used to describe the change in the output category labels. If the
**-c**flag is set, area statistics (in percentage of covered area) are
written to stdout or to a .csv file if indicated in the parameter
**csv_path**.

## EXAMPLE

```sh
r.change.stats input=classification_2016,classification_2020 output=change_2016_2020
# Computes a change map between both classifications, the resulting change map will be labelled according to input raster category values, e.g.
# 1002  Change from 20 to 10
# 1003  Change from 30 to 10
# ...

r.change.stats -flc input=classification_2016,classification_2020 output=change_2016_2020 window_size=9 csv_path=statistics.csv
# Computes a change map between both classifications, applies a mode fui the result, and saves area statistics of changed areas in a .csv file.
# Both resulting map and statistics are labelled according to labels of the input rasters, e.g.
# 1002 Change from low vegetation to forest 1.45%
# 1003 Change from water to forest 0.00%
# ...
```

## SEE ALSO

*[r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html),
[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html),
[r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html),
[r.change.info](r.change.info.md) (addon)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

