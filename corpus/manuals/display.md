<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## GRASS 8.6.0dev Reference Manual

**Geographic Resources Analysis Support System**, commonly referred to as [GRASS](https://grass.osgeo.org), is a [Geographic Information System](https://en.wikipedia.org/wiki/Geographic_information_system) (GIS) used for geospatial data management and analysis, image processing, graphics/maps production, spatial modeling, and visualization. GRASS is currently used in academic and commercial settings around the world, as well as by many governmental agencies and environmental consulting companies.

This reference manual details the use of modules distributed with Geographic Resources Analysis Support System (GRASS), an open source ([GNU GPLed](https://www.gnu.org/licenses/gpl.html)), image processing and geographic information system (GIS).

Go [back to help overview](index.html)

### Display commands:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td data-valign="top"><a href="d.background.html">d.background</a></td>
<td>Fills the graphics display frame with user defined color.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.barscale.html">d.barscale</a></td>
<td>Displays a barscale on the graphics monitor.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.colorlist.html">d.colorlist</a></td>
<td>Outputs a list of all available display colors.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.colortable.html">d.colortable</a></td>
<td>Displays the color table associated with a raster map layer.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.correlate.html">d.correlate</a></td>
<td>Prints a graph of the correlation between raster maps (in pairs).</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.erase.html">d.erase</a></td>
<td>Erases the contents of the active graphics display frame with user defined color.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.font.html">d.font</a></td>
<td>Selects the font in which text will be displayed on the user's graphics monitor.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.fontlist.html">d.fontlist</a></td>
<td>Lists the available fonts.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.frame.html">d.frame</a></td>
<td>Manages display frames on the user's graphics monitor.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.geodesic.html">d.geodesic</a></td>
<td>Displays a geodesic line, tracing the shortest distance between two geographic points along a great circle, in a longitude/latitude data set.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.graph.html">d.graph</a></td>
<td>Program for generating and displaying simple graphics on the display monitor.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.grid.html">d.grid</a></td>
<td>Overlays a user-specified grid in the active display frame on the graphics monitor.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.his.html">d.his</a></td>
<td>Displays the result obtained by combining hue, intensity, and saturation (HIS) values from user-specified input raster map layers.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.histogram.html">d.histogram</a></td>
<td>Displays a histogram in the form of a pie or bar chart for a user-specified raster map.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.info.html">d.info</a></td>
<td>Displays information about the active display monitor.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.labels.html">d.labels</a></td>
<td>Displays text labels (created with v.label) to the active frame on the graphics monitor.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.legend.html">d.legend</a></td>
<td>Displays a legend for a 2D or 3D raster map in the active frame of the graphics monitor.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.legend.vect.html">d.legend.vect</a></td>
<td>Displays a vector legend in the active graphics frame.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.linegraph.html">d.linegraph</a></td>
<td>Generates and displays simple line graphs in the active graphics monitor display frame.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.mon.html">d.mon</a></td>
<td>Controls graphics display monitors from the command line.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.northarrow.html">d.northarrow</a></td>
<td>Displays a north arrow on the graphics monitor.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.out.file.html">d.out.file</a></td>
<td>Saves the contents of the active display monitor to a graphics file.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.path.html">d.path</a></td>
<td>Finds shortest path for selected starting and ending node.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.polar.html">d.polar</a></td>
<td>Draws polar diagram of angle map such as aspect or flow directions</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.profile.html">d.profile</a></td>
<td>Plots profile of a transect.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.rast.arrow.html">d.rast.arrow</a></td>
<td>Draws arrows representing cell aspect direction for a raster map containing aspect data.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.rast.edit.html">d.rast.edit</a></td>
<td>Edits cell values in a raster map.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.rast.html">d.rast</a></td>
<td>Displays user-specified raster map in the active graphics frame.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.rast.leg.html">d.rast.leg</a></td>
<td>Displays a raster map and its legend on a graphics window</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.rast.num.html">d.rast.num</a></td>
<td>Overlays cell category values on a raster map displayed in the active graphics frame.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.redraw.html">d.redraw</a></td>
<td>Redraws the content of currently selected monitor.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.rgb.html">d.rgb</a></td>
<td>Displays three user-specified raster maps as red, green, and blue overlays in the active graphics frame.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.rhumbline.html">d.rhumbline</a></td>
<td>Displays the rhumbline joining two longitude/latitude coordinates.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.shade.html">d.shade</a></td>
<td>Drapes a color raster over an shaded relief or aspect map.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.text.html">d.text</a></td>
<td>Draws text in the active display frame on the graphics monitor using the current font.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.title.html">d.title</a></td>
<td>Create a TITLE for a raster map in a form suitable for display with d.text.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.to.rast.html">d.to.rast</a></td>
<td>Saves the contents of the active display monitor to a raster map.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.vect.chart.html">d.vect.chart</a></td>
<td>Displays charts of vector data in the active frame on the graphics monitor.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.vect.html">d.vect</a></td>
<td>Displays user-specified vector map in the active graphics frame.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.vect.thematic.html">d.vect.thematic</a></td>
<td>Displays a thematic vector map in the active graphics frame.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.what.rast.html">d.what.rast</a></td>
<td>Allows the user to interactively query raster map layers at user-selected locations.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="d.what.vect.html">d.what.vect</a></td>
<td>Allows the user to interactively query vector map layers at user-selected locations.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="d.where.html">d.where</a></td>
<td>Identifies the geographic coordinates associated with point locations given in display coordinates.</td>
</tr>
</tbody>
</table>

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
