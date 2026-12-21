<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.support*** - Allows creation and/or modification of raster map layer support files.

## KEYWORDS

[raster](raster.html), [metadata](topic_metadata.html)

## SYNOPSIS

<div id="name">

**r.support**  

</div>

**r.support --help**  

<div id="synopsis">

**r.support** \[-**bsnd**\] **map**=*name* \[**title**=*phrase*\] \[**history**=*phrase*\] \[**units**=*string*\] \[**vdatum**=*string*\] \[**source1**=*phrase*\] \[**source2**=*phrase*\] \[**description**=*phrase*\] \[**raster**=*string*\] \[**loadhistory**=*name*\] \[**savehistory**=*name*\] \[**semantic_label**=*phrase*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Delete the semantic label

**-s**  
Update statistics (histogram, range)

**-n**  
Create/reset the null file

**-d**  
Delete the null file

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

**map**=*name* **\[required\]**  
Name of raster map

**title**=*phrase*  
Title for resultant raster map

**history**=*phrase*  
Text to append to the next line of the map's metadata file

**units**=*string*  
Text to use for map data units

**vdatum**=*string*  
Text to use for map vertical datum

**source1**=*phrase*  
Text to use for data source, line 1

**source2**=*phrase*  
Text to use for data source, line 2

**description**=*phrase*  
Text to use for data description or keyword(s)

**raster**=*string*  
Raster map from which to copy category table

**loadhistory**=*name*  
Text file from which to load history

**savehistory**=*name*  
Text file in which to save history

**semantic_label**=*phrase*  
Semantic label e.g. S2_8A

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#raster-semantic-labels-and-band-management" class="toc">Raster semantic labels and band management</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#update-statistics" class="toc">Update statistics</a>
  - <a href="#update-title" class="toc">Update Title</a>
  - <a href="#append-to-history-metadata" class="toc">Append to History Metadata</a>
  - <a href="#update-units-display" class="toc">Update Units Display</a>
  - <a href="#set-semantic-label" class="toc">Set semantic label</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

**r.support** allows the user to create and/or edit raster map support information. Editing of raster map color tables, category labels, header, history, semantic label elements and title is supported. Category labels can also be copied from another raster map.

### <span id="raster-semantic-labels-and-band-management">Raster semantic labels and band management</span>

Raster semantic label concept is similar to dimension name in other GIS and remote sensing applications. Most common usage will be assigning a remote sensing platform sensor band identifier to the raster map metadata, although any identifier is supported (see [i.band.library](i.band.library.html)). Raster semantic label is suggested to work with imagery classification tools.

## <span id="examples">EXAMPLES</span>

These examples are based on the North Carolina dataset, more specifically the *landuse* raster map. Copy the landuse map to the current mapset

<div class="code">

    g.copy raster=landuse,my_landuse

</div>

### <span id="update-statistics">Update statistics</span>

<div class="code">

    r.support -s map=my_landuse

</div>

### <span id="update-title">Update Title</span>

<div class="code">

    r.support map=my_landuse title="Landuse copied"

</div>

### <span id="append-to-history-metadata">Append to History Metadata</span>

<div class="code">

    r.support map=my_landuse history="Copied from PERMANENT mapset"

</div>

### <span id="update-units-display">Update Units Display</span>

<div class="code">

    r.support map=my_landuse units=meter

</div>

### <span id="set-semantic-label">Set semantic label</span>

Note: landuse map doesn't confirm to CORINE specification. This is an example only.

<div class="code">

    r.support map=my_landuse semantic_label=CORINE_LULC

</div>

## <span id="notes">NOTES</span>

If metadata options such as **title** or **history** are given the module will run non-interactively. If only the map name is given *r.support* will run interactively within a terminal shell and the user with be prompted for input.

Freeform metadata information is stored in a "`hist`" file which may be appended to by using the **history** option. Currently this is limited to 50 lines of text with a maximum line length of 78 characters. Any input larger than this will be wrapped to the next line. All other metadata strings available as standard options are limited to 79 characters.

## <span id="see-also">SEE ALSO</span>

*[i.band.library](i.band.library.html), [r.category](r.category.html), [r.describe](r.describe.html), [r.info](r.info.html), [r.null](r.null.html), [r.region](r.region.html), [r.report](r.report.html), [r.semantic.label](r.semantic.label.html), [r.timestamp](r.timestamp.html)*

## <span id="authors">AUTHORS</span>

Micharl Shapiro, CERL: Original author  
[Brad Douglas](MAILTO:rez@touchofmadness.com): GRASS 6 Port  
M. Hamish Bowman: command line enhancements  
Markus Neteler: category copy from other map  
Maris Nartiss: semantic label management

## SOURCE CODE

Available at: [r.support source code](https://github.com/OSGeo/grass/tree/main/raster/r.support) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.support))

Latest change: Monday Nov 23 23:08:38 2026 in commit: 42346ca2e05b2b323e31f34a9e0147a0138f0ffd

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
