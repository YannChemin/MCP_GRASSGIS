<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.group*** - Creates, edits, and lists groups of imagery data.

## KEYWORDS

[imagery](imagery.html), [map management](topic_map_management.html)

## SYNOPSIS

<div id="name">

**i.group**  

</div>

**i.group --help**  

<div id="synopsis">

**i.group** \[-**rlsg**\] **group**=*name* \[**subgroup**=*name*\] \[**input**=*name*\[,*name*,...\]\] \[**file**=*name*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Remove selected files from specified group or subgroup

**-l**  
List files from specified (sub)group

**-s**  
List subgroups from specified group

**-g**  
Print in shell script style \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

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

**group**=*name* **\[required\]**  
Name of imagery group

**subgroup**=*name*  
Name of imagery subgroup

**input**=*name\[,*name*,...\]*  
Name of raster map(s) to include in group

**file**=*name*  
Input file with one raster map name per line

**format**=*name* **\[required\]**  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Human readable text output

**shell**: shell script style text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.group* allows the user to collect raster map layers in an imagery group by assigning them to user-named subgroups or other groups. This enables the user to run analyses on any combination of the raster map layers in a group. The user creates the groups and subgroups and selects the raster map layers that are to reside in them. Imagery analysis programs like *[g.gui.gcp](g.gui.gcp.html)*, *[i.rectify](i.rectify.html)*, *[i.ortho.photo](i.ortho.photo.html)* and others ask the user for the name of an imagery group whose data are to be analyzed. Imagery analysis programs like *[i.cluster](i.cluster.html)* and *[i.maxlik](i.maxlik.html)* ask the user for the imagery group and imagery subgroup whose data are to be analyzed.

## <span id="notes">NOTES</span>

Subgroup names may not contain more than 12 characters.

### <span id="example">EXAMPLE</span>

This example runs in the "landsat" mapset of the North Carolina sample dataset. The following command creates a group and subgroup containing only the visible light bands of Landsat-7:

<div class="code">

    i.group group=vis_bands subgroup=vis_bands input=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30

</div>

## <span id="see-also">SEE ALSO</span>

The GRASS 4 *[Image Processing manual](https://grass.osgeo.org/gdp/imagery/grass4_image_processing.pdf)*

*[g.gui.gcp](g.gui.gcp.html), [i.cluster](i.cluster.html), [i.maxlik](i.maxlik.html), [i.rectify](i.rectify.html), [i.ortho.photo](i.ortho.photo.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory  
Parser support: Bob Covill (Tekmap, Canada)

## SOURCE CODE

Available at: [i.group source code](https://github.com/OSGeo/grass/tree/main/imagery/i.group) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.group))

Latest change: Saturday Oct 10 09:29:46 2026 in commit: f562b42be6dfca99ee3aac5aee57b37605829184

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
