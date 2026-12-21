<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.support*** - Modifies the metadata of a space time dataset.

## KEYWORDS

[temporal](temporal.html), [metadata](topic_metadata.html), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.support**  

</div>

**t.support --help**  

<div id="synopsis">

**t.support** \[-**mu**\] **input**=*name* \[**semantictype**=*string*\] \[**type**=*name*\] \[**title**=*string*\] \[**description**=*string*\] \[**aggr_type**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Update the metadata information and spatial extent of registered maps from the GRASS spatial database

Check for removed maps and delete them from the temporal database and all effected space time datasets

**-u**  
Update metadata information, temporal and spatial extent from registered maps based on database entries.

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

**input**=*name* **\[required\]**  
Name of the input space time dataset

**semantictype**=*string*  
Semantic type of the space time dataset

Options: *min, max, sum, mean*

Default: *mean*

**type**=*name*  
Type of the input space time dataset

Options: *strds, stvds, str3ds*

Default: *strds*

**title**=*string*  
Title of the space time dataset

**description**=*string*  
Description of the space time dataset

**aggr_type**=*string*  
Aggregation type of the space time raster or 3D raster dataset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *t.support* module is dedicated to modify and update the metadata of a space time dataset.

The title, description and the semantic type can be modified.

The flag *-u* allows updating the STDS metadata from registered map layers. This is useful in case the map layers have been modified without using temporal commands.

The flag *-m* will update the metadata from registered maps, but also checks if the registered map layers have been removed from the spatial database. It deletes missing map layers from the space time dataset register table and the temporal database.

## <span id="examples">EXAMPLES</span>

Modification of title and description of space time raster dataset *A*.

<div class="code">

    t.support type=strds input=tempmean_monthly title="Monthly temperature for North Carolina" \
              description="Dataset with monthly temperature for North Carolina"

</div>

Update the metadata of space time raster dataset *A* and check for removed map layers.

<div class="code">

    t.support -m type=strds input=tempmean_monthly

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.support source code](https://github.com/OSGeo/grass/tree/main/temporal/t.support) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.support))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
