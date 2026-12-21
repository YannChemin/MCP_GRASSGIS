<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.gadm*** - Downloads GADM global administrative boundaries and imports them.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [administrative boundaries](keywords.html#administrative%20boundaries), [GADM](keywords.html#GADM)

## SYNOPSIS

<div id="name">

**v.in.gadm**  

</div>

**v.in.gadm --help**  

<div id="synopsis">

**v.in.gadm** \[-**lfo**\] **url**=*string* **directory**=*name* \[**layer**=*string*\] \[**output**=*name*\] \[**extent**=*string*\] \[**snap**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List available layers in the GADM GeoPackage and exit

**-f**  
Force re-download and re-extraction of the GADM archive

**-o**  
Override projection check (use current project's projection)

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**url**=*string* **\[required\]**  
URL of the GADM GeoPackage zip archive

Default: *https://geodata.ucdavis.edu/gadm/gadm4.1/gadm_410-gpkg.zip*

**directory**=*name* **\[required\]**  
Directory to store the downloaded and extracted GADM data

Default: *\$HOME/GISDATA*

**layer**=*string*  
Name of the layer within the GADM GeoPackage to import

**output**=*name*  
Name for output vector map

**extent**=*string*  
Output extent

Options: *input, region*

Default: *input*

**input**: Raster/Vector map extent

**region**: Current region extent

**snap**=*float*  
Snapping threshold for boundaries

A suitable threshold is estimated during import if not specified

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.gadm* downloads the [GADM](https://gadm.org/) 4.1 global administrative boundaries GeoPackage archive, extracts it, and imports one of its layers into the current GRASS project/mapset using [v.import](v.import.html).

By default the archive is downloaded from <https://geodata.ucdavis.edu/gadm/gadm4.1/gadm_410-gpkg.zip> into **directory** (default `$HOME/GISDATA`). If a matching archive already exists in that directory it is reused; use the *-f* flag to force a fresh download and extraction.

The default archive contains a single layer (`gadm_410`) holding all 356,508 administrative boundary features worldwide, at their finest available level, with one attribute column per administrative level (`GID_0`/`NAME_0` for the country, `GID_1`/`NAME_1` for the first subdivision, and so on up to level 5). When the GeoPackage contains only one layer it is selected automatically; the **layer** option only needs to be set for GeoPackages that hold several layers (e.g. per-country GADM downloads). Use the *-l* flag to list the layer names available in the downloaded GeoPackage without importing anything.

Since all administrative levels are already columns of a single flat layer, splitting out a given level (e.g. country boundaries only) is a matter of running [v.extract](v.extract.html) or [v.dissolve](v.dissolve.html) on the imported map using the corresponding `GID_`/`NAME_` column, rather than of choosing a different layer name.

## <span id="examples">EXAMPLES</span>

Import the GADM boundaries (downloads the archive into `$HOME/GISDATA` if not already present, and auto-selects the single available layer):

<div class="code">

    v.in.gadm output=gadm_410

</div>

Limit the import to the current region:

<div class="code">

    v.in.gadm output=gadm_410 extent=region

</div>

Dissolve the imported boundaries to the country level (GID_0):

<div class="code">

    v.dissolve input=gadm_410 column=GID_0 output=gadm_countries

</div>

List the layers available in the GADM GeoPackage without importing:

<div class="code">

    v.in.gadm -l

</div>

Force re-download of the archive, e.g. after a new GADM release:

<div class="code">

    v.in.gadm -f output=gadm_410

</div>

## <span id="see-also">SEE ALSO</span>

*[v.import](v.import.html), [v.in.ogr](v.in.ogr.html), [v.extract](v.extract.html), [v.dissolve](v.dissolve.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [v.in.gadm source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/v.in.gadm) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/v.in.gadm))

Latest change: Thursday Aug 20 09:11:35 2026 in commit: 76bbb715cfe43722004141232f28a83034c5e84d

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
