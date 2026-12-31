# v.profile.points

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.profile.points`
> **Language**: make, python. Entry point: `v.profile.points.py`.
> **Status**: local source; not necessarily published online.

Creates a profile (transect) from points

## Interface (from parser directives / C definitions)

Flags:

- `-z` Start the z coordinates at 0 instead of the actual height

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| line_input |  | no |  |  | Vector line prepared ahead |
| point_input |  | no |  |  | Vector map with points |
| file_input |  | no |  |  | File to be imported using v.in.lidar |
| width | double | no |  |  | Default with is 5% of the profile length |

## Source map

- `v.profile.points.py`: `cleanup@96`, `create_tmp_map_name@103`, `main@109`

## Documentation found in the project

<!-- source: v.profile.points.html -->

## DESCRIPTION

*v.profile.points* creates profile (transect) from vector point map or a lidar point cloud stored in a LAS file.

<div align="center" style="margin: 10px">

![r.profile.points sample output](v_profile_points.png)  
*Figure: Profile (transect) of a lidar point cloud, closer points are darker, further points are lighter*

</div>

### Workflow in GUI

First Map Display should contain some base layers such as point density raster or digital elevation model. First Map Display should contain the resulting profile or profiles. Optionally a grid overlay can be added. The "Zoom to selected map layers" button in the Map Display toolbar should be used to zoom to the newly created profile. The **coordinates** option in the Line tab can be activated, deactivated, or cleared during the work as need.

<div align="center" style="margin: 10px">

[<img src="v_profile_points_workspace.png" width="600" alt="r.profile.points sample output" />](v_profile_points_workspace.png)  
*Figure: Creating the profile in GUI: running module from the top left window; selecting line points in the Map Display in the top right; resulting profile in the bottom.*

</div>

## NOTES

ASCII files such as CSV can be profiled after import and raster maps can be profiles after conversion to vector points. It is advantageous to limit the import or the conversion just to the area of interest to avoid unnecessary overhead.

## EXAMPLE

<div class="code">

    v.profile.points input_file=.../points.las output=points_profile width=5 \
        coord=2090904,731231,2091435,731252

</div>

## AUTHOR

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: v.profile.points.md -->

## DESCRIPTION

*v.profile.points* creates profile (transect) from vector point map or a
lidar point cloud stored in a LAS file.

![image-alt](v_profile_points.png)  
*Figure: Profile (transect) of a lidar point cloud, closer points are
darker, further points are lighter*

### Workflow in GUI

First Map Display should contain some base layers such as point density
raster or digital elevation model. First Map Display should contain the
resulting profile or profiles. Optionally a grid overlay can be added.
The "Zoom to selected map layers" button in the Map Display toolbar
should be used to zoom to the newly created profile. The **coordinates**
option in the Line tab can be activated, deactivated, or cleared during
the work as need.

[![image-alt](v_profile_points_workspace.png)](v_profile_points_workspace.png)  
*Figure: Creating the profile in GUI: running module from the top left
window; selecting line points in the Map Display in the top right;
resulting profile in the bottom.*

## NOTES

ASCII files such as CSV can be profiled after import and raster maps can
be profiles after conversion to vector points. It is advantageous to
limit the import or the conversion just to the area of interest to avoid
unnecessary overhead.

## EXAMPLE

```sh
v.profile.points input_file=.../points.las output=points_profile width=5 \
    coord=2090904,731231,2091435,731252
```

## AUTHOR

Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

