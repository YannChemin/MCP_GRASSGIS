<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.remove*** - Removes space time datasets from temporal database.

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [remove](keywords.html#remove), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.remove**  

</div>

**t.remove --help**  

<div id="synopsis">

**t.remove** \[-**rfd**\] \[**inputs**=*name*\[,*name*,...\]\] \[**type**=*string*\] \[**file**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Remove stds and unregister maps from temporal database

**-f**  
Force removal (required for actual deletion of files)

**-d**  
Remove stds, unregister maps from temporal database and delete them from mapset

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

**inputs**=*name\[,*name*,...\]*  
Name of the input space time datasets

**type**=*string*  
Type of the space time dataset, default is strds

Options: *strds, str3ds, stvds*

Default: *strds*

**file**=*name*  
Input file with dataset names, one per line

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *t.remove* removes space time datasets (STRDS, STR3DS, STVDS) from the temporal database. In other words, by default it deletes the relevant database entries. It can also unregister maps from temporal database using the recursive mode **-r** (recursive).

Optionally, also the raster, 3D raster and vector maps of the space time datasets can be removed from the current mapset using the **-d** (delete) flag. All removals only work if **-f** (force) flag is used.

## <span id="example">EXAMPLE</span>

In this example a space time raster dataset (STRDS) named **precip_months_sum** will be created using a subset of the monthly precipitation raster maps from the North Carolina climate sample data set.  
In order to be able to show the case of recursive removal without deleting the original sample data, we generate new data by means of computing yearly precipitation sums. Eventually, all newly produced data (STRDS and raster maps) are removed:

<div class="code">

    # Create new and empty STRDS
    t.create output=precip_months_sum semantictype=mean \
      title="Monthly sum of precipitation" \
      description="Monthly sum of precipitation for the \
      North Carolina sample data"

    # Register maps from sample dataset (selecting a subset with g.list)
    t.register -i type=raster input=precip_months_sum \
      maps=$(g.list type=raster pattern="201*_precip" separator=comma) \
      start="2010-01-01" increment="1 months"

    # Create some new data by aggregating with 1 years granularity
    t.rast.aggregate input=precip_months_sum \
      output=precip_years_sum basename=precip_years_sum \
      granularity="1 years" method=sum

    # Remove all newly produced data:

    # a) the aggregated STRDS with 1 years granularity along with its raster maps
    t.remove -df type=strds input=precip_years_sum

    # b) the STRDS with 1 months granularity, but not the original sample data
    t.remove -f type=strds input=precip_months_sum

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.info](t.info.html), [t.register](t.register.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.remove source code](https://github.com/OSGeo/grass/tree/main/temporal/t.remove) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.remove))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
