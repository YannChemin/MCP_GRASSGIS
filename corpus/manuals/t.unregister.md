<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.unregister*** - Unregisters raster, vector and raster3d maps from the temporal database or a specific space time dataset.

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [unregister](keywords.html#unregister), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.unregister**  

</div>

**t.unregister --help**  

<div id="synopsis">

**t.unregister** \[**input**=*name*\] \[**file**=*name*\] \[**type**=*name*\] \[**maps**=*name*\[,*name*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

### Parameters:

**input**=*name*  
Name of the input space time dataset

**file**=*name*  
Input file with map names, one per line

**type**=*name*  
Type of the input map

Options: *raster, vector, raster_3d*

Default: *raster*

**maps**=*name\[,*name*,...\]*  
Name(s) of existing raster, vector or raster3d map(s) to unregister

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#input-file-format" class="toc">INPUT FILE FORMAT</a>
  - <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *t.unregister* module is designed to unregister raster, 3D raster and vector map layers from space time datasets and the temporal database.

Map layer that should be unregistered from the temporal database can be specified as a list of comma separated map names or using a text file, that contains one map layer name per line. By default the map type that should be unregistered is set to raster. The option*type* must be used to specify 3D raster or vector map layer types.

## <span id="input-file-format">INPUT FILE FORMAT</span>

Specification of map names:

<div class="code">

    a1
    a2
    a3
    a4
    a5
    a6

</div>

### <span id="note">NOTE</span>

In case the *input* option is used to specify a space time dataset the maps are only unregistered from the space time dataset, but not from the temporal database. The reason is that maps can be registered in multiple space time datasets and there is a need to unregister them from a specific STDS without affecting other STDS.

## <span id="example">EXAMPLE</span>

In this example a precipitation map it is registered into temperature dataset, so the wrong map will be unregister.

<div class="code">


    t.register -i type=raster input=tempmean_monthly@climate_2009_2012 \
        maps=2012_01_precip \
        start="2013-01-01" increment="1 month"

    # We unregister raster map 2012_01_precip from a space time dataset,
    # the raster maps are still present in the temporal database
    t.unregister type=raster input=tempmean_monthly@climate_2009_2012 maps=2012_01_precip

    # We unregister raster map 2012_01_precip from the temporal database, hence
    # the time stamps are removed
    t.unregister type=raster maps=2012_01_precip

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.unregister source code](https://github.com/OSGeo/grass/tree/main/temporal/t.unregister) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.unregister))

Latest change: Tuesday Nov 17 12:19:36 2026 in commit: c86706275d093fdceab099dedf8a0421269e901d

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
