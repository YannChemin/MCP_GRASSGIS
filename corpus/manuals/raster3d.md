<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## GRASS 8.6.0dev Reference Manual

**Geographic Resources Analysis Support System**, commonly referred to as [GRASS](https://grass.osgeo.org), is a [Geographic Information System](https://en.wikipedia.org/wiki/Geographic_information_system) (GIS) used for geospatial data management and analysis, image processing, graphics/maps production, spatial modeling, and visualization. GRASS is currently used in academic and commercial settings around the world, as well as by many governmental agencies and environmental consulting companies.

This reference manual details the use of modules distributed with Geographic Resources Analysis Support System (GRASS), an open source ([GNU GPLed](https://www.gnu.org/licenses/gpl.html)), image processing and geographic information system (GIS).

Go to [3D raster introduction](raster3dintro.html) \| [topics](topics.html)

Go [back to help overview](index.html)

### 3D raster commands:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td data-valign="top"><a href="r3.colors.html">r3.colors</a></td>
<td>Creates/modifies the color table associated with a 3D raster map.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.colors.out.html">r3.colors.out</a></td>
<td>Exports the color table associated with a 3D raster map.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.cross.rast.html">r3.cross.rast</a></td>
<td>Creates cross section 2D raster map from 3D raster map based on 2D elevation map</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.flow.html">r3.flow</a></td>
<td>Computes 3D flow lines and 3D flow accumulation.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.gradient.html">r3.gradient</a></td>
<td>Computes gradient of a 3D raster map and outputs gradient components as three 3D raster maps.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.gwflow.html">r3.gwflow</a></td>
<td>Numerical calculation program for transient, confined groundwater flow in three dimensions.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.in.ascii.html">r3.in.ascii</a></td>
<td>Converts a 3D ASCII raster text file into a (binary) 3D raster map.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.in.bin.html">r3.in.bin</a></td>
<td>Imports a binary raster file into a GRASS 3D raster map.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.in.v5d.html">r3.in.v5d</a></td>
<td>Import 3-dimensional Vis5D files.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.in.xyz.html">r3.in.xyz</a></td>
<td>Create a 3D raster map from an assemblage of many coordinates using univariate statistics</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.info.html">r3.info</a></td>
<td>Outputs basic information about a user-specified 3D raster map layer.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.mapcalc.html">r3.mapcalc</a></td>
<td>Raster map calculator.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.mask.html">r3.mask</a></td>
<td>Establishes the current working 3D raster mask.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.mkdspf.html">r3.mkdspf</a></td>
<td>Creates a display file from an existing 3D raster map according to specified threshold levels.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.neighbors.html">r3.neighbors</a></td>
<td>Makes each voxel value a function of the values assigned to the voxels around it, and stores new voxel values in an output 3D raster map</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.null.html">r3.null</a></td>
<td>Explicitly create the 3D NULL-value bitmap file.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.out.ascii.html">r3.out.ascii</a></td>
<td>Converts a 3D raster map layer into a ASCII text file.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.out.bin.html">r3.out.bin</a></td>
<td>Exports a GRASS 3D raster map to a binary array.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.out.netcdf.html">r3.out.netcdf</a></td>
<td>Export a 3D raster map as netCDF file.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.out.v5d.html">r3.out.v5d</a></td>
<td>Exports GRASS 3D raster map to 3-dimensional Vis5D file.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.out.vtk.html">r3.out.vtk</a></td>
<td>Converts 3D raster maps into the VTK-ASCII format.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.retile.html">r3.retile</a></td>
<td>Retiles an existing 3D raster map with user defined x, y and z tile size.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.stats.html">r3.stats</a></td>
<td>Generates volume statistics for 3D raster maps.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.support.html">r3.support</a></td>
<td>Allows creation and/or modification of 3D raster map layer support files.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.timestamp.html">r3.timestamp</a></td>
<td>Modifies a timestamp for a 3D raster map.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="r3.to.rast.html">r3.to.rast</a></td>
<td>Converts 3D raster maps to 2D raster maps</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="r3.univar.html">r3.univar</a></td>
<td>Calculates univariate statistics from the non-null cells of a 3D raster map.<br />
</td>
</tr>
</tbody>
</table>

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
