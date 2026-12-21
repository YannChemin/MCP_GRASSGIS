<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.info.iso*** - Creates metadata based on ISO standard for specified vector map.

## KEYWORDS

[vector](vector.html), [metadata](topic_metadata.html), [iso](keywords.html#iso)

## SYNOPSIS

<div id="name">

**v.info.iso**  

</div>

**v.info.iso --help**  

<div id="synopsis">

**v.info.iso** **map**=*name* \[**profile**=*string*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of vector map

Or data source for direct OGR access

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

*v.info.iso* creates metadata of vector maps according to [ISO 19115](https://www.iso.org/standard/26020.html).

The module also allows conversion of metadata from native GRASS format to ISO-based format.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

### <span id="naming-of-metadata-files-and-storage">Naming of metadata files and storage</span>

Default location for exported metadata files is *metadata* directory in the map's mapset. If the name for output metadata file is not specified by **output** option than the name is built from map's type and its name. For raster maps, the prefix derived from the current nomenclature is *raster*, for vector maps *vector*. File ends with *.xml* extension.

For example default metadata file name for raster map "basins" is *vector_basins.xml*.

### <span id="metadata-profile">Metadata profile</span>

The *basic* profile is substituted from intersection between items stored in GRASS native metadata format and INSPIRE profile. The intersect (subset) includes all available GRASS metadata. Metadata which cannot be assigned to ISO based attributes are stored in metadata attribute *abstract*. The *inspire* profile fulfills the criteria of INSPIRE profile. Values which are not able to get from native GRASS metadata are filled by text string `'$NULL'`. This rule applies to both profiles.

## <span id="examples">EXAMPLES</span>

Export metadata using *basic* profile (default):

<div class="code">

    v.info.iso map=basins

</div>

Export metadata using *inspire* profile:

<div class="code">

    v.info.iso map=basins profile=inspire

</div>

## <span id="see-also">SEE ALSO</span>

*[v.info](https://grass.osgeo.org/grass-stable/manuals/v.info.html), [r.info.iso](r.info.iso.html), [g.gui.metadata](g.gui.metadata.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2014](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Margherita Di Leo, Martin Landa)

## SOURCE CODE

Available at: [v.info.iso source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/v.info.iso) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/v.info.iso))

Latest change: Sunday Feb 15 05:33:58 2026 in commit: 14d04cbe0b53f8b0d1bebaf743ffc99bd151648a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
