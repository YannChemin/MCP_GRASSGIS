<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## GRASS Quickstart

<div class="toc">

#### Table of contents

- <a href="#grass-started-in-the-default-project,-now-what?" class="toc">GRASS started in the default project, now what?</a>
  - <a href="#creating-a-new-project-with-the-project-wizard" class="toc">Creating a New project with the Project Wizard</a>
  - <a href="#importing-data" class="toc">Importing data</a>
- <a href="#text-based-startup-and-project-creation" class="toc">Text-based startup and project creation</a>
- <a href="#see-also" class="toc">See also</a>

</div>

When [launching](grass.html) GRASS for the first time, you will open a **default project** "world_latlog_wgs84" where you can find a map layer called "country_boundaries" showing a world map in the WGS84 coordinate system.

![\[GRASS after first startup\]](grass_start.png)

  

The main component of the Data tab is the *Data Catalog* which shows the GRASS hierarchical structure consisting of database ![\[GRASS Database\]](grassdb.png), project ![\[project\]](location.png) and mapset ![\[mapset\]](mapset.png).

![\[GRASS Database\]](grassdb.png) **GRASS database** (directory with projects)  
Running GRASS for the first time, a folder named "grassdata" is automatically created. Depending on your operating system, you can find it in your \$HOME directory (\*nix) or My Documents (MS Windows).

![\[project\]](location.png) **project** (previously called location)  
A project is defined by its coordinate reference system (CRS). In the case of the default project, it is a geographic coordinate reference system WGS84 (EPSG:4326). If you have data in another CRS than WGS84, you should create a new project corresponding to your system.

![\[mapset\]](mapset.png) **mapset** (a subproject)  
Each project can have many mapsets for managing different aspects of a project or project's subregions. When creating a new project, GRASS automatically creates a special mapset called PERMANENT where the core data for the project can be stored.

For more info about data hierarchy, see [GRASS Database](grass_database.html) page.

## <span id="grass-started-in-the-default-project,-now-what?">GRASS started in the default project, now what?</span>

First, if you would like to get to know GRASS better before importing your own data, please download provided samples such as the "North Carolina" dataset. You can simply reach them through "Download sample project to current database" management icon ![\[Download project\]](location-download.png).

To work with your own data, you typically want to first create a new project with a [coordinate reference system (CRS)](https://en.wikipedia.org/wiki/Spatial_reference_system) suitable for your study area or one that matches your data's CRS. The Project Wizard ![\[Add project\]](location-add.png) will help you with that by guiding you through a series of dialogs to browse and select predefined projections (also via EPSG code) or to define individual projections.

### <span id="creating-a-new-project-with-the-project-wizard">Creating a New project with the Project Wizard</span>

If you know the CRS of your data or study area, you can fill [EPSG code](https://spatialreference.org/) or description and Project Wizard finds appropriate CRS from a predefined list of projections. If you do not know CRS of you data, you can read it from your georeferenced data file (e.g. shapefile or GeoTiff file with the related metadata properly included).

### <span id="importing-data">Importing data</span>

After creating a new project, you are ready to import your data. You can use simple raster or vector data import ![\[Raster import\]](raster-import.png), ![\[Vector import\]](vector-import.png) or a variety of more specialized tools. If the data's CRS does not match your project's CRS, data will be automatically reprojected. After import your raster or vector data are added as a layer to Map Display. To change layer properties, go to Display tab. To analyze your data, search for a tool in the Modules tab.

## <span id="text-based-startup-and-project-creation">Text-based startup and project creation</span>

GRASS can be run entirely without using the graphical user interface. See [examples](grass.html) of running GRASS from a command line.

## <span id="see-also">See also</span>

*[GRASS Reference Manual](index.html)  
[GRASS startup program manual page](grass.html)  
[GRASS tutorials and books](https://grass.osgeo.org/learn/)*

[List of EPSG codes](https://spatialreference.org/) (Database of worldwide coordinate systems), [CRS Explorer - PROJ codes](https://crs-explorer.proj.org/), and [EPSG Geodetic Parameter Dataset](https://epsg.org/)

## SOURCE CODE

Available at: [GRASS Quickstart source code](https://github.com/OSGeo/grass/tree/main/lib/init) ([history](https://github.com/OSGeo/grass/commits/main/lib/init))

Latest change: Tuesday Nov 24 22:54:24 2026 in commit: 819d7e1872681545d1df70d13087f241a49e968f

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
