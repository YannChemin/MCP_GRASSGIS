# v.boxplot

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.boxplot`
> **Language**: make, python. Entry point: `v.boxplot.py`.
> **Status**: local source; not necessarily published online.

Draws a boxplot of values from a specified attribute column in a vector dataset, with an optional grouping based on categories in another column.

## Interface (from parser directives / C definitions)

Flags:

- `-h` Draw the boxplot horizontal
- `-o` Draw boxplot(s) with outliers
- `-n` Draw boxplot(s) with notch
- `-r` rotate x-axis labels
- `-g` Add grid lines

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| column |  | yes |  |  | Attribute column value to be plotted |
| group_by |  | no |  |  | Attribute column with categories to group the data by |
| plot_dimensions | string | no |  |  | Dimensions (width,height) of the figure in inches |
| dpi | integer | no |  | 100 | resolution of plot |
| fontsize | integer | no |  | 10 | Default font size |
| order | string | no |  |  | Sort boxplots based on their median values |
| axis_limits | string | no |  |  | min and max value of y-axis, or x-axis if -h flag is set) |
| bx_color |  | no |  | white | Color of boxplots |
| bx_blcolor |  | no |  | black | Color of the borderlines of the boxplots |
| bx_width | double | no |  | 0.75 | The width of the boxplots (0,1]) |
| bx_lw | double | no |  | 1 | The boxplots border, whisker and cap line width |
| median_lw | double | no |  | 1.1 | width of the boxplot median line |
| median_color |  | no |  | orange | Color of median |
| flier_marker | string | no |  | o | Set flier marker (see https://matplotlib.org/stable/api/markers_api.html for options) |
| flier_size | string | no |  | 2 | Set the flier size |
| flier_color |  | no |  | black | Set the flier color |

## Source map

- `v.boxplot.py`: `lazy_import_py_modules@231`, `get_valid_color@247`, `main@261`

## Documentation found in the project

<!-- source: v.boxplot.html -->

## DESCRIPTION

The *v.boxplot* module draws a boxplot of the values in a vector **map** attribute **column**. Users can use the **where** option to select a subset of the attribute table. Values in the column can also be grouped according to the categories in another column (**group_by**), creating separate boxplots for each group.

Options to customize the appearance of the plot include rotating the plot and x-axis labels, adding notches, removing outliers, and defining the colors of various boxplot components. By default, the resulting plot is displayed on the screen. However, users can save the plot to a file by specifying the desired width, height, and resolution. The format of the saved file is determined by the provided file extension. For example, if `plot_output = outputfile.png`, the plot will be saved as a PNG file.

## EXAMPLE

### Example 1

Use the vector layer `schools_wake` from the [NC sample dataset](https://grass.osgeo.org/download/data/) to create boxplots of the core capacity of schools in Wake County, North Carolina. Use the **Where** clause to exclude all records with no data. Use the **-o** flag to draw outliers.

<div class="code">

    v.boxplot -n -o map=schools_wake column=CORECAPACI where="CORECAPACI >0"

</div>

<div align="center" style="margin: 10px">

[<img src="v_boxplot_01.png" data-border="0" alt="v.boxplot: Boxplot of core capacity of schools in Wake County." />](v_boxplot_01.png)  
*Figure 1: Boxplot of core capacity of schools in Wake County.*

</div>

### Example 2

Use the vector layer `schools_wake` from the [NC sample dataset](https://grass.osgeo.org/download/data/) to create boxplots of the core capacity of the schools in Wake County, North Carolina, grouped by city. Use the **Where** clause to exclude all records with missing data. Use the **-o** flag to draw outliers.

<div class="code">

    v.boxplot -h -o map=schools_wake column=CORECAPACI where="CORECAPACI >0" group_by=ADDRCITY order=ascending

</div>

<div align="center" style="margin: 10px">

[<img src="v_boxplot_02.png" data-border="0" alt="v.boxplot: Boxplot of core capacity of schools in Wake County, grouped by city" />](v_boxplot_02.png)  
*Figure 2: Boxplot of core capacity of schools in Wake County, grouped by city.*

</div>

## SEE ALSO

*[v.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/v.scatterplot.html), [d.vect.colhist](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colhist.html), [r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html), [t.rast.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html), [r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html) [r3.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r3.scatterplot.html)*

## AUTHOR

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

<!-- source: v.boxplot.md -->

## DESCRIPTION

The *v.boxplot* module draws a boxplot of the values in a vector **map**
attribute **column**. Users can use the **where** option to select a
subset of the attribute table. Values in the column can also be grouped
according to the categories in another column (**group\_by**), creating
separate boxplots for each group.

Options to customize the appearance of the plot include rotating the
plot and x-axis labels, adding notches, removing outliers, and defining
the colors of various boxplot components. By default, the resulting plot
is displayed on the screen. However, users can save the plot to a file
by specifying the desired width, height, and resolution. The format of
the saved file is determined by the provided file extension. For
example, if `plot_output = outputfile.png`, the plot will be saved as a
PNG file.

## EXAMPLE

### Example 1

Use the vector layer `schools_wake` from the [NC sample
dataset](https://grass.osgeo.org/download/data/) to create boxplots of
the core capacity of schools in Wake County, North Carolina. Use the
**Where** clause to exclude all records with no data. Use the **-o**
flag to draw outliers.

```sh
v.boxplot -n -o map=schools_wake column=CORECAPACI where="CORECAPACI >0"
```

[![image-alt](v_boxplot_01.png)](v_boxplot_01.png)  
*Figure 1: Boxplot of core capacity of schools in Wake County.*

### Example 2

Use the vector layer `schools_wake` from the [NC sample
dataset](https://grass.osgeo.org/download/data/) to create boxplots of
the core capacity of the schools in Wake County, North Carolina, grouped
by city. Use the **Where** clause to exclude all records with missing
data. Use the **-o** flag to draw outliers.

```sh
v.boxplot -h -o map=schools_wake column=CORECAPACI where="CORECAPACI >0" group_by=ADDRCITY order=ascending
```

[![image-alt](v_boxplot_02.png)](v_boxplot_02.png)  
*Figure 2: Boxplot of core capacity of schools in Wake County, grouped
by city.*

## SEE ALSO

*[v.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/v.scatterplot.html),
[d.vect.colhist](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colhist.html),
[r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html),
[r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html),
[t.rast.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html),
[r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html)
[r3.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r3.scatterplot.html)*

## AUTHOR

[Paulo van Breugel](https://ecodiv.earth), [HAS green
academy](https://has.nl), [Innovative Biomonitoring research
group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/),
[Climate-robust Landscapes research
group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

