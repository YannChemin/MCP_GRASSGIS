<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.create*** - Creates a space time dataset.

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [create](keywords.html#create), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.create**  

</div>

**t.create --help**  

<div id="synopsis">

**t.create** **output**=*name* \[**type**=*name*\] \[**temporaltype**=*name*\] **semantictype**=*string* **title**=*string* **description**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name of the output space time dataset

**type**=*name*  
Type of the output space time dataset

Options: *strds, stvds, str3ds*

Default: *strds*

**temporaltype**=*name*  
The temporal type of the space time dataset

Options: *absolute, relative*

Default: *absolute*

**semantictype**=*string* **\[required\]**  
Semantic type of the space time dataset

Options: *min, max, sum, mean*

Default: *mean*

**title**=*string* **\[required\]**  
Title of the new space time dataset

**description**=*string* **\[required\]**  
Description of the new space time dataset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#absolute-strds-dataset" class="toc">Absolute STRDS dataset</a>
  - <a href="#relative-stvds-dataset" class="toc">Relative STVDS dataset</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.create* is used to create space time datasets of type raster (STRDS), 3D raster (STR3DS) and vector (STVDS).

Space time datasets represent spatio-temporal fields in the temporal GRASS framework. They are designed to collect any amount of time stamped maps with time intervals and time instances. The temporal type of a space time dataset can be absolute (means with a fixed date) or relative (only sequential maps) and must be set during dataset creation along with the name and the description.

Time stamped maps can registered in and unregistered from space time datasets. The spatio-temporal extent as well as the metadata of a space time dataset is derived from its registered maps. Hence the metadata is dependent from the dataset type (raster, 3D raster, vector).

## <span id="example">EXAMPLE</span>

### <span id="absolute-strds-dataset">Absolute STRDS dataset</span>

Create a raster space time datasets

<div class="code">

    t.create type=strds temporaltype=absolute \
             output=precipitation_monthly \
             title="Monthly precipitation" \
             description="Dataset with monthly precipitation"

</div>

### <span id="relative-stvds-dataset">Relative STVDS dataset</span>

Create a vector space time datasets

<div class="code">

    t.create type=stvds temporaltype=relative \
             output=precipitation_monthly_30y \
             title="Monthly precipitation 30 years" \
             description="Test dataset with monthly average \
             precipitation in the last 30 year"

</div>

## <span id="see-also">SEE ALSO</span>

*[t.register](t.register.html), [t.remove](t.remove.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.create source code](https://github.com/OSGeo/grass/tree/main/temporal/t.create) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.create))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
