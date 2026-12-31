# r.vol.dem

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.vol.dem`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Input DEMs (at least 2) in raster format. Bottom DEM first

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| labels |  |  |  |  | List of label values, one for each 3D layer |
| errormap |  |  |  |  | Raster map to represent topology errors in input DEMs |
| algorithm |  |  |  | up | 3D flood fill algorithm to use |

## Source map

- `chull.c`: `freeMem@127`, `MakeNullVertex@227`, `ReadVertices@246`, `Dump@272`, `Print@371`, `SubVec@487`, `DoubleTriangle@509`, `ConstructHull@573`, `AddOne@628`, `VolumeSign@683`, `Volumei@717`, `PrintPoint@751`, `MakeConeFace@765`, `MakeCcw@806`, `MakeNullEdge@842`, `MakeNullFace@859`, `MakeFace@878`, `CleanUp@921`, `CleanEdges@933`, `CleanFaces@972`, `CleanVertices@998`, `Collinear@1040`, `Consistency@1058`, `Convexity@1095`, `CheckEuler@1129`, `Checks@1152`, `PrintOut@1189`, `PrintVertices@1198`, `PrintEdges@1218`, `PrintFaces@1240`
- `main.c`: `isValue@161`, `isUnset@175`, `isMask@183`, `isNull@191`, `cut@228`, `adjust_zrange@256`, `check_zrange@263`, `check_topologies@348`, `interpolate_up@459`, `interpolate_down@573`, `count_3d_cells@772`, `output_ascii@813`, `output_ascii_points@856`, `output_ascii_hulls@940`, `output_vtk@1115`, `main@1153`

## Documentation found in the project

<!-- source: r.vol.dem.html -->

## DESCRIPTION

*r.vol.dem* interpolates a voxel model from a series of DEMs by flood filling the voxel space in between. The module is able to calculate voxel maps between at least two DEMs. The algorithm is based on a so-called "Flood-filling" algorithm. Since a date, label or category number of an e.g., archaeological stratum represents always the value for the entire stratum it would be more suitable to fill the entire 3D unit with this single value.

The input bottom and top DEMs represent each the bottom and top border for the "voxeled" stratum, in this case the implicit structure. Before running the *r.vol.dem* module, one needs to adjust the three-dimensional extent of the 3D interpolation which works as an analytical mask in the GRASS GIS module *g.region*. This procedure adjusts additionally the voxel's size which influences the 3D resolution of the entire stratum. Furthermore, it is possible to adjust the height and width of the voxel in order to obtain a cube or cuboid voxel shape. In general, the smaller the voxel's size the higher the resolution, the more precise 3D units.

## NOTES

The input data for the 3D interpolation which requires at least two raster DEMs. They have to be entered in a certain rank, with the lowest, according to elevation, DEM first.

The list of label values is one for each 3D layer (labels=value): Since one can enter an infinite number of DEMs it is possible adjust certain labels for each 3D layer. If they are not specified, labelling starts with layer 0. The numbers are given always upwards disregarding the algorithm direction.

The *errormap* raster map is to represent topology errors in input DEMs. This option does not yet create a real map but gives the coordinates where intersections of DEMs occur.

The *algorithm* parameter is used to select the 3D flood fill algorithm to use. The user can chose between an up or down filling direction. The default adjustment is the upwards algorithm. The results can become very different according to the shape and extension of the DEMs.

The *-c* flag calculates 3D cell counts for each layer: This option counts the number of voxels for each 3D layer label. Unfortunately, this count is not stored in the *r3.info* information. Thus, if one needs this information afterwards, one has to repeat the whole calculation.

The *-f* flag fills through NULL value areas in DEMs: Null value areas are areas which lie outside a 3D layer defined by two successive DEMs in the input command. In the case, where a 3D layer is limited not only from one unit surface, e.g. on top, this flag allows a further 3D interpolation until the next DEM or the region's margin.

<img src="r_vol_dem_layerdown.jpg" data-border="1" />  
Layer down NULL filling behaviour of *r.vol.dem*

<img src="r_vol_dem_layerup.jpg" data-border="1" />  
Layer up NULL filling behaviour of *r.vol.dem*

The *-g* flag exports voxel model as vector points: This option creates a vector point for each interpolated voxel. This became necessary because of the lack of suitable representation in the visualisation module nivz in GRASS GIS 6. Nevertheless, the points can be represented virtually as cubes in nviz which gives an idea of the voxel layer. Unfortunately, there is still an error in the module using this flag (state 01.06.2006) that can be corrected by the following procedure: The module *r.vol.dem* creates a temporary txt-file in the HOME directory. Opening this file one will find a line which starts with "# v.in.ascii". This line needs to be copied without the \#-sign and executed in the GRASS bash shell.

The *-p* flag exports VTK point data instead of cell data: This option reflects the fact that the visualisation program ParaView which treats cell data and point data differently in comparison to the program GRASS GIS. Hence, if one wants to visualise GRASS voxel in ParaView, this flag is recommended. The VTK floating point precision is 1/1000 of the current GRASS location's map unit.

The *-q* flag disables on-screen progress display: This option does not yet work.

The *-s* flag skips topology error checking: The module checks the input DEMs for intersection before running the algorithm. If such an unwanted intersection is found, the algorithm creates an errormap (see *errormap* option) and stops the entire 3D interpolation process. Using this flag one can skip this precaution.

The *-v* flag generates a vtk-file for visualisation with e.g. ParaView: Since the GRASS visualisation module nviz is unable to show voxel as (semitransparent) cubes, the Open Source visualisation program ParaView is now commonly used for the visualisation of GRASS GIS maps and especially for 3D visualisations. Hence, the output GRASS GIS files have to be converted into a ParaView readable format.

The *-z* flag fits active region's z range to input DEMs: This option does not yet work.

## EXAMPLE

<div class="code">

    tbd

</div>

## SEE ALSO

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.to.rast3](https://grass.osgeo.org/grass-stable/manuals/r.to.rast3.html), [r.to.rast3elev](https://grass.osgeo.org/grass-stable/manuals/r.to.rast3elev.html)*

[Screenhot gallery](http://undine-lieberwirth.info/?page_id=8)

## AUTHORS

Software: Benjamin Ducke  
Documentation: Undine Lieberwirth

<!-- source: r.vol.dem.md -->

## DESCRIPTION

*r.vol.dem* interpolates a voxel model from a series of DEMs by flood
filling the voxel space in between. The module is able to calculate
voxel maps between at least two DEMs. The algorithm is based on a
so-called "Flood-filling" algorithm. Since a date, label or category
number of an e.g., archaeological stratum represents always the value
for the entire stratum it would be more suitable to fill the entire 3D
unit with this single value.

The input bottom and top DEMs represent each the bottom and top border
for the "voxeled" stratum, in this case the implicit structure. Before
running the *r.vol.dem* module, one needs to adjust the
three-dimensional extent of the 3D interpolation which works as an
analytical mask in the GRASS GIS module *g.region*. This procedure
adjusts additionally the voxel's size which influences the 3D resolution
of the entire stratum. Furthermore, it is possible to adjust the height
and width of the voxel in order to obtain a cube or cuboid voxel shape.
In general, the smaller the voxel's size the higher the resolution, the
more precise 3D units.

## NOTES

The input data for the 3D interpolation which requires at least two
raster DEMs. They have to be entered in a certain rank, with the lowest,
according to elevation, DEM first.

The list of label values is one for each 3D layer (labels=value): Since
one can enter an infinite number of DEMs it is possible adjust certain
labels for each 3D layer. If they are not specified, labelling starts
with layer 0. The numbers are given always upwards disregarding the
algorithm direction.

The *errormap* raster map is to represent topology errors in input DEMs.
This option does not yet create a real map but gives the coordinates
where intersections of DEMs occur.

The *algorithm* parameter is used to select the 3D flood fill algorithm
to use. The user can chose between an up or down filling direction. The
default adjustment is the upwards algorithm. The results can become very
different according to the shape and extension of the DEMs.

The *-c* flag calculates 3D cell counts for each layer: This option
counts the number of voxels for each 3D layer label. Unfortunately, this
count is not stored in the *r3.info* information. Thus, if one needs
this information afterwards, one has to repeat the whole calculation.

The *-f* flag fills through NULL value areas in DEMs: Null value areas
are areas which lie outside a 3D layer defined by two successive DEMs in
the input command. In the case, where a 3D layer is limited not only
from one unit surface, e.g. on top, this flag allows a further 3D
interpolation until the next DEM or the region's margin.

![image-alt](r_vol_dem_layerdown.jpg)  
Layer down NULL filling behaviour of *r.vol.dem*

![image-alt](r_vol_dem_layerup.jpg)  
Layer up NULL filling behaviour of *r.vol.dem*

The *-g* flag exports voxel model as vector points: This option creates
a vector point for each interpolated voxel. This became necessary
because of the lack of suitable representation in the visualisation
module nivz in GRASS GIS 6. Nevertheless, the points can be represented
virtually as cubes in nviz which gives an idea of the voxel layer.
Unfortunately, there is still an error in the module using this flag
(state 01.06.2006) that can be corrected by the following procedure: The
module *r.vol.dem* creates a temporary txt-file in the HOME directory.
Opening this file one will find a line which starts with "\#
v.in.ascii". This line needs to be copied without the \#-sign and
executed in the GRASS bash shell.

The *-p* flag exports VTK point data instead of cell data: This option
reflects the fact that the visualisation program ParaView which treats
cell data and point data differently in comparison to the program GRASS
GIS. Hence, if one wants to visualise GRASS voxel in ParaView, this flag
is recommended. The VTK floating point precision is 1/1000 of the
current GRASS location's map unit.

The *-q* flag disables on-screen progress display: This option does not
yet work.

The *-s* flag skips topology error checking: The module checks the input
DEMs for intersection before running the algorithm. If such an unwanted
intersection is found, the algorithm creates an errormap (see *errormap*
option) and stops the entire 3D interpolation process. Using this flag
one can skip this precaution.

The *-v* flag generates a vtk-file for visualisation with e.g. ParaView:
Since the GRASS visualisation module nviz is unable to show voxel as
(semitransparent) cubes, the Open Source visualisation program ParaView
is now commonly used for the visualisation of GRASS GIS maps and
especially for 3D visualisations. Hence, the output GRASS GIS files have
to be converted into a ParaView readable format.

The *-z* flag fits active region's z range to input DEMs: This option
does not yet work.

## SEE ALSO

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html),
[r.to.rast3](https://grass.osgeo.org/grass-stable/manuals/r.to.rast3.html),
[r.to.rast3elev](https://grass.osgeo.org/grass-stable/manuals/r.to.rast3elev.html)*

[Screenhot gallery](http://undine-lieberwirth.info/?page_id=8)

## AUTHORS

Software: Benjamin Ducke  
Documentation: Undine Lieberwirth

