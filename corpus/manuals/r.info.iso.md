<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.info.iso*** - Creates metadata based on ISO standard for specified raster map.

## KEYWORDS

[raster](raster.html), [metadata](topic_metadata.html), [iso](keywords.html#iso)

## SYNOPSIS

<div id="name">

**r.info.iso**  

</div>

**r.info.iso --help**  

<div id="synopsis">

**r.info.iso** **map**=*name* \[**profile**=*string*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**profile**=*string*  
Metadata profile based on ISO

INSPIRE profile is not filled properly (unknown values are filled with '\$NULL')

Options: *basic, inspire*

Default: *basic*

**output**=*name*  
Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#naming-of-metadata-files-and-storage" class="toc">Naming of metadata files and storage</a>
  - <a href="#metadata-profile" class="toc">Metadata profile</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.info.iso* creates metadata of raster maps according to [ISO 19115](https://www.iso.org/standard/26020.html).

The module also allows conversion of metadata from native GRASS format to ISO-based format.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

### <span id="naming-of-metadata-files-and-storage">Naming of metadata files and storage</span>

Default location for exported metadata files is *metadata* directory in the map's mapset. If the name for output metadata file is not specified by **output** option than the name is built from map's type and its name. For raster maps, the prefix derived from the current nomenclature is *raster*, for vector maps *vector*. File ends with *.xml* extension.

For example default metadata file name for raster map "elevation" is *cell_elevation.xml*.

### <span id="metadata-profile">Metadata profile</span>

The *basic* profile is substituted from intersection between items stored in GRASS native metadata format and INSPIRE profile. The intersect (subset) includes all available GRASS metadata. Metadata which cannot be assigned to ISO based attributes are stored in metadata attribute *abstract*. The *inspire* profile fulfills the criteria of INSPIRE profile. Values which are not able to get from native GRASS metadata are filled by text string `'$NULL'`. This rule applies to both profiles.

## <span id="examples">EXAMPLES</span>

Export metadata using *basic* profile (default):

<div class="code">

    r.info.iso map=elevation

</div>

Export metadata using *inspire* profile:

<div class="code">

    r.info.iso map=elevation profile=inspire

</div>

## <span id="see-also">SEE ALSO</span>

*[r.info](https://grass.osgeo.org/grass-stable/manuals/r.info.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2014](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Margherita Di Leo, Martin Landa)

## SOURCE CODE

Available at: [r.info.iso source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/r.info.iso) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/r.info.iso))

Latest change: Sunday Feb 15 05:33:58 2026 in commit: 14d04cbe0b53f8b0d1bebaf743ffc99bd151648a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
