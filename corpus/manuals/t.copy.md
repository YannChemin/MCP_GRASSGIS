<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.copy*** - Creates a copy of a space time raster dataset.

## KEYWORDS

[temporal](temporal.html), [copy](topic_copy.html), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.copy**  

</div>

**t.copy --help**  

<div id="synopsis">

**t.copy** \[-**c**\] **input**=*name* \[**type**=*name*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Also copy maps of the space-time dataset

By default the old maps are only registered in the new dataset.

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

**input**=*name* **\[required\]**  
Name of the input space time dataset

**type**=*name*  
Type of the input space time dataset

Options: *strds, str3ds, stvds*

Default: *strds*

**output**=*name* **\[required\]**  
Name of the output space time dataset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The purpose of **t.copy** is to create a copy of a space time dataset. The new space time dataset will be located in the current mapset, whereas the old space time dataset can be located in a different mapset as long as this mapset is in the search path.

If the *-c* flag is given, the maps of the old space time dataset will also be copied to the current mapset, otherwise the original maps will be simply registered in the temporal database. The new copies will have the same name as the old maps.

## <span id="notes">NOTES</span>

A fully qualified name for the input space-time dataset is only required if space-time datasets with the same name exist in different mapsets.

## <span id="example">EXAMPLE</span>

In the North Carolina sample dataset with the separately available mapset *modis_lst* included, copy the space-time raster dataset *LST_Day_monthly@modis_lst* to the current mapset *user1*:

<div class="code">

    g.mapsets mapset=modis_lst operation=add
    t.copy input=LST_Day_monthly@modis_lst type=strds output=LST_Day_monthly

</div>

## <span id="see-also">SEE ALSO</span>

*[t.rast.extract](t.rast.extract.html), [t.rast3d.extract](t.rast3d.extract.html), [t.vect.extract](t.vect.extract.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Markus Metz, [mundialis](https://www.mundialis.de)

## SOURCE CODE

Available at: [t.copy source code](https://github.com/OSGeo/grass/tree/main/temporal/t.copy) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.copy))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
