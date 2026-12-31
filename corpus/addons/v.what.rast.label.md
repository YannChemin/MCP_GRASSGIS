# v.what.rast.label

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.what.rast.label`
> **Language**: make, python. Entry point: `v.what.rast.label.py`.
> **Status**: local source; not necessarily published online.

Uploads raster values and labels to vector point layer

## Interface (from parser directives / C definitions)

Flags:

- `-o` Include columns of input vector map
- `-c` Include point coordinates

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| vector |  | yes |  |  | Name vector points map for which to add raster values & labels |
| raster |  | yes | yes |  | Name of raster map(s) with labels to be queried |
| raster2 |  | no | yes |  | Name of raster map(s) without labels to be queried |
| name |  | yes |  |  | Name of output point layer |

## Source map

- `v.what.rast.label.py`: `tmpname@79`, `cleanup@86`, `main@99`

## Documentation found in the project

<!-- source: v.what.rast.label.html -->

## DESCRIPTION

*v.what.rast.label* retrieves raster values and labels from one or more given raster maps for each point stored in the input vector map. The name of the columns with the raster values start with *ID\_*, followed by the name of the raster layer from which the values are taken. For the name of the column with the raster labels, the name of the raster from which the label is taken is used.

Optionally, the user can define raster layers without labels. In that case only the raster values are uploaded to a column with the name of that raster.

Another option is to add columns with point coordinates to the attribute table of the output vector layer.

The user can opt to include the attribute columns of the input vector layer in the output. In that case, the columns with the raster values and labels will appear after the columns from the input vector layer.

## NOTES

Points and centroids with shared category number cannot be processed. To solve this, unique categories may be added with v.category in a separate layer. See *v.what.rast* for details.

If you only want to upload raster values at positions of vector points to the attribute table of that vector layer, use *v.what.rast* instead.

## EXAMPLES

Get the POI within the bounds of the land use map.

<div class="code">

    g.region raster=landuse
    v.in.region output=regionbounds
    v.select ainput=points_of_interest binput=regionbounds output=POI_select operator=within

</div>

Extract raster values and labels from landuse map. Columns from the input map (POI_select) are not included.

<div class="code">

    v.what.rast.label vector=POI_select raster=landuse raster2=elevation output=POI_landuse1

</div>

Extract raster values and labels from landuse map. Use the -0 flag to include the columns from the input map (POI_select)

<div class="code">

    v.what.rast.label -o vector=POI_select raster=landuse raster2=elevation output=POI_landuse2

</div>

Extract raster values and labels from landuse map and values from elevation map. Use the -0 flag to include the columns from the input map (POI_select)

<div class="code">

    v.what.rast.label -o vector=POI_select@user1 raster=landuse raster2=elevation output=POI_landuse3

</div>

Extract raster values and labels from landuse map and values from elevation map. Use the -0 flag to include the columns from the input map (POI_select). Use the -c flag to include the point coordinates

<div class="code">

    v.what.rast.label -o -c vector=POI_select@user1 raster=landuse@PERMANENT raster2=elevation@PERMANENT output=POI_landuse4

</div>

## SEE ALSO

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html), [v.what.rast.multi](v.what.rast.multi.html) (addon)*

## AUTHORS

*Paulo van Breugel*

<!-- source: v.what.rast.label.md -->

## DESCRIPTION

*v.what.rast.label* retrieves raster values and labels from one or more
given raster maps for each point stored in the input vector map. The
name of the columns with the raster values start with *ID\_*, followed
by the name of the raster layer from which the values are taken. For the
name of the column with the raster labels, the name of the raster from
which the label is taken is used.

Optionally, the user can define raster layers without labels. In that
case only the raster values are uploaded to a column with the name of
that raster.

Another option is to add columns with point coordinates to the attribute
table of the output vector layer.

The user can opt to include the attribute columns of the input vector
layer in the output. In that case, the columns with the raster values
and labels will appear after the columns from the input vector layer.

## NOTES

Points and centroids with shared category number cannot be processed. To
solve this, unique categories may be added with v.category in a separate
layer. See *v.what.rast* for details.

If you only want to upload raster values at positions of vector points
to the attribute table of that vector layer, use *v.what.rast* instead.

## EXAMPLES

Get the POI within the bounds of the land use map.

```sh
g.region raster=landuse
v.in.region output=regionbounds
v.select ainput=points_of_interest binput=regionbounds output=POI_select operator=within
```

Extract raster values and labels from landuse map. Columns from the
input map (POI\_select) are not included.

```sh
v.what.rast.label vector=POI_select raster=landuse raster2=elevation output=POI_landuse1
```

Extract raster values and labels from landuse map. Use the -0 flag to
include the columns from the input map (POI\_select)

```sh
v.what.rast.label -o vector=POI_select raster=landuse raster2=elevation output=POI_landuse2
```

Extract raster values and labels from landuse map and values from
elevation map. Use the -0 flag to include the columns from the input map
(POI\_select)

```sh
v.what.rast.label -o vector=POI_select@user1 raster=landuse raster2=elevation output=POI_landuse3
```

Extract raster values and labels from landuse map and values from
elevation map. Use the -0 flag to include the columns from the input map
(POI\_select). Use the -c flag to include the point coordinates

```sh
v.what.rast.label -o -c vector=POI_select@user1 raster=landuse@PERMANENT raster2=elevation@PERMANENT output=POI_landuse4
```

## SEE ALSO

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html),
[v.what.rast.multi](v.what.rast.multi.md) (addon)*

## AUTHORS

Paulo van Breugel | [HAS green academy](https://has.nl), University of
Applied Sciences | [Climate-robust Landscapes research
group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)
| [Innovative Bio-Monitoring research
group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/)
| Contact: [Ecodiv.earth](https://ecodiv.earth)

