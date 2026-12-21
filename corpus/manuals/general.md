<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## GRASS 8.6.0dev Reference Manual

**Geographic Resources Analysis Support System**, commonly referred to as [GRASS](https://grass.osgeo.org), is a [Geographic Information System](https://en.wikipedia.org/wiki/Geographic_information_system) (GIS) used for geospatial data management and analysis, image processing, graphics/maps production, spatial modeling, and visualization. GRASS is currently used in academic and commercial settings around the world, as well as by many governmental agencies and environmental consulting companies.

This reference manual details the use of modules distributed with Geographic Resources Analysis Support System (GRASS), an open source ([GNU GPLed](https://www.gnu.org/licenses/gpl.html)), image processing and geographic information system (GIS).

Go [back to help overview](index.html)

### General commands:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td data-valign="top"><a href="g.access.html">g.access</a></td>
<td>Controls access to the current mapset for other users on the system.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.cairocomp.html">g.cairocomp</a></td>
<td>Overlays multiple X Pixmaps.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.copy.html">g.copy</a></td>
<td>Creates copies of maps and other elements<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.dirseps.html">g.dirseps</a></td>
<td>Internal GRASS utility for converting directory separator characters.<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.download.location.html">g.download.location</a></td>
<td>Download GRASS project (location) from the web<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.download.project.html">g.download.project</a></td>
<td>Download GRASS project from the web<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.extension.all.html">g.extension.all</a></td>
<td>Rebuilds or removes all locally installed GRASS Addons extensions.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.extension.html">g.extension</a></td>
<td>Maintains GRASS Addons extensions in local GRASS installation.<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.filename.html">g.filename</a></td>
<td>Prints GRASS data base file names.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.findetc.html">g.findetc</a></td>
<td>Searches for GRASS support files.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.findfile.html">g.findfile</a></td>
<td>Searches for GRASS data base files and sets variables for the shell.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gisenv.html">g.gisenv</a></td>
<td>Outputs and modifies the user's current GRASS variable settings.<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.animation.html">g.gui.animation</a></td>
<td>Tool for animating a series of raster and vector maps or a space time raster or vector dataset.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.datacatalog.html">g.gui.datacatalog</a></td>
<td>Tool for browsing, modifying and managing GRASS maps.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.dbmgr.html">g.gui.dbmgr</a></td>
<td>Launches graphical attribute table manager.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.gcp.html">g.gui.gcp</a></td>
<td>Georectifies a map and allows managing Ground Control Points.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.gmodeler.html">g.gui.gmodeler</a></td>
<td>Graphical Modeler.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.html">g.gui</a></td>
<td>Launches a GRASS graphical user interface (GUI) session.<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.iclass.html">g.gui.iclass</a></td>
<td>Tool for supervised classification of imagery data.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.image2target.html">g.gui.image2target</a></td>
<td>Georectifies a map and allows managing Ground Control Points for 3D correction.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.mapswipe.html">g.gui.mapswipe</a></td>
<td>Interactively compares two maps by swiping a visibility bar.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.photo2image.html">g.gui.photo2image</a></td>
<td>Corrects scanning distortions of a paper photo.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.psmap.html">g.gui.psmap</a></td>
<td>Tool for creating hardcopy map outputs.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.rdigit.html">g.gui.rdigit</a></td>
<td>Interactive editing and digitizing of raster maps.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.rlisetup.html">g.gui.rlisetup</a></td>
<td>Configuration tool for r.li modules.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.timeline.html">g.gui.timeline</a></td>
<td>Allows comparing temporal datasets by displaying their temporal extents in a plot.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.gui.tplot.html">g.gui.tplot</a></td>
<td>Plots the values of temporal datasets.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.gui.vdigit.html">g.gui.vdigit</a></td>
<td>Interactive editing and digitization of vector maps.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.list.html">g.list</a></td>
<td>Lists available GRASS data base files of the user-specified data type optionally using the search pattern.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.manual.html">g.manual</a></td>
<td>Displays the manual pages of GRASS modules.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.mapset.html">g.mapset</a></td>
<td>Changes or reports current mapset.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.mapsets.html">g.mapsets</a></td>
<td>Modifies or reports the user's current mapset search path.<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.message.html">g.message</a></td>
<td>Prints a message, warning, progress info, or fatal error in the GRASS way.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.mkfontcap.html">g.mkfontcap</a></td>
<td>Generates the font configuration file by scanning various directories for fonts.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.parser.html">g.parser</a></td>
<td>Provides automated parser, GUI, and help support for GRASS scripts.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.pnmcomp.html">g.pnmcomp</a></td>
<td>Overlays multiple PPM image files.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.ppmtopng.html">g.ppmtopng</a></td>
<td>Converts between PPM/PGM and PNG image formats.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.proj.html">g.proj</a></td>
<td>Prints or modifies GRASS projection information files (in various coordinate system descriptions).<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.region.html">g.region</a></td>
<td>Manages the boundary definitions for the geographic region.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.remove.html">g.remove</a></td>
<td>Removes data base element files from the user's current mapset using the search pattern.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.rename.html">g.rename</a></td>
<td>Renames data base element files in the user's current mapset.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.search.modules.html">g.search.modules</a></td>
<td>Search in GRASS modules using keywords</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="g.tempfile.html">g.tempfile</a></td>
<td>Creates a temporary file and prints it's file name.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="g.version.html">g.version</a></td>
<td>Displays GRASS version info.<br />
</td>
</tr>
</tbody>
</table>

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
