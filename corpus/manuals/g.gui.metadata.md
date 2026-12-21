<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.metadata*** - Graphical ISO/INSPIRE metadata editor.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**g.gui.metadata**  

</div>

**g.gui.metadata --help**  

<div id="synopsis">

**g.gui.metadata** \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#naming-of-metadata-files-and-storage" class="toc">Naming of metadata files and storage</a>
  - <a href="#metadata-profile" class="toc">Metadata profile</a>
  - <a href="#creation-of-metadata" class="toc">Creation of metadata</a>
  - <a href="#defining-templates" class="toc">Defining templates</a>
  - <a href="#editing-metadata-of-multiple-map-selection" class="toc">Editing metadata of multiple map selection</a>
  - <a href="#validation-of-metadata-profile-" class="toc">Validation of metadata profile</a>
  - <a href="#updating-grass-native-metadata-" class="toc">Updating GRASS native metadata</a>
  - <a href="#creating-reports-for-grass-maps-in-pdf-format" class="toc">Creating reports for GRASS maps in PDF format</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.gui.metadata* supports advanced tools for metadata management according to [ISO 19115](https://www.iso.org/standard/26020.html).

The metadata editor includes a graphical interface for converting metadata from r.info and v.info into ISO based metadata, editing metadata files and creating metadata templates. In addition, the graphical module allows validating INSPIRE and GRASS Basic profile.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see the dedicated [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

### <span id="naming-of-metadata-files-and-storage">Naming of metadata files and storage</span>

Default location for exported metadata files is the *metadata* directory in the map's mapset. For raster maps, the prefix derived from the current nomenclature is *raster*, and for vector maps *vector*. The files end with *.xml* extension.

For example, default metadata file name for the vector map "roads" is *vector_roads.xml*.

### <span id="metadata-profile">Metadata profile</span>

The *basic* profile is substituted from intersection between items stored in GRASS native metadata format and INSPIRE profile. The intersect (subset) includes all available GRASS metadata. Metadata which cannot be assigned to ISO based attributes are stored in metadata attribute *abstract*. The *inspire* profile fulfills the criteria of INSPIRE profile. Values that cannot be read from native GRASS metadata are filled by the text string `'$NULL'`. This rule applies for both profiles.

#### Profile for temporal dataset

This function is based on t.info.iso which allows to create ISO based metadata for temporal maps. Product of this function cannot be compiled by INSPIRE profile because an additional attribute from ISO 19115 package have been added.

### <span id="creation-of-metadata">Creation of metadata</span>

The editor offers two editing modes. The first one allows to create metadata from selected GRASS maps from an active location. The second one allows editing of an external metadata file.

#### Metadata editor for spatial and temporal maps

The basis of this editor is similar to r\|v.info.iso. After the selection of the map, the editor converts native metadata of map to ISO based metadata. By exported xml file is metadata editor initialized. There are three options to select: **basic**, **inspire** or **load custom**. The last one allows to load a metadata profile from a file, for example in the case of using a predefined template. The intersection of GRASS Basic profile (all the available metadata for the selected map) and loaded custom profile will proceed with this selection.

#### External metadata editor

This editor mode allows to load user own templates and xml files for editing. This option does not support any connection with GRASS maps metadata.

### <span id="defining-templates">Defining templates</span>

This function allows to create pattern of metadata profile. In other words it supports defining fixed values to template. When using created template, the editor does not initialize texts inputs of defined values. These attributes are only visible in the Tree Browser in the editor. Direct link on this function is multiple editing mode (see below).

If the check-box of metadata attribute is checked, the OWSLib object in the template will be replaced by value. Unchecked attributes will not change this 'part' of the template.

The yellow background of the text fields indicates metadata attributes that cannot be read from GRASS map information.

### <span id="editing-metadata-of-multiple-map-selection">Editing metadata of multiple map selection</span>

This option can be used by selecting multiple maps in the data catalog. It is possible to use predifined templates with this editing mode.

### <span id="validation-of-metadata-profile-">Validation of metadata profile</span>

On the right side of editor there is a validator of metadata. Currently, validator is able to validate two build-in profiles.

### <span id="updating-grass-native-metadata-">Updating GRASS native metadata</span>

The g.gui.metadata module allows to update native GRASS metadata with the modules r.support and v.support. The intersection between ISO based metadata and r\|v.support is limited by the available parameters for these modules.

### <span id="creating-reports-for-grass-maps-in-pdf-format">Creating reports for GRASS maps in PDF format</span>

This function allows to automatically generate metadata reports as PDF documents. Missing values are replaced by "Unknown" string.

## <span id="see-also">SEE ALSO</span>

*[r.info](https://grass.osgeo.org/grass-stable/manuals/r.info.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html) [db.csw.harvest](db.csw.harvest) [db.csw.admin](db.csw.admin) [db.csw.run](db.csw.run)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2014](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Margherita Di Leo, Martin Landa)

## SOURCE CODE

Available at: [g.gui.metadata source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/g.gui.metadata) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/g.gui.metadata))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
