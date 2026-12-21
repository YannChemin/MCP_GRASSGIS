<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.disaggregate.population*** - Disaggregates population based on vector admin areas, vector urban areas and a high resolution population raster data.

## KEYWORDS

[vector](vector.html), [raster](topic_raster.html), [disaggregation](keywords.html#disaggregation)

## SYNOPSIS

<div id="name">

**v.disaggregate.population**  

</div>

**v.disaggregate.population --help**  

<div id="synopsis">

**v.disaggregate.population** **population_vector**=*name* \[**population_column**=*string*\] **population_raster**=*name* **output**=*name* **urban_vector**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**population_vector**=*name* **\[required\]**  
Vector map containing population to be disaggregated in a column

Or data source for direct OGR access

**population_column**=*string*  
Column of input vector map with population information

**population_raster**=*name* **\[required\]**  
High resolution population raster map

Name of input raster map

**output**=*name* **\[required\]**  
Name of output raster map

Name for output raster map

**urban_vector**=*name* **\[required\]**  
Vector containing urban areas (all other areas must be nodata)

Or data source for direct OGR access

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.disaggregate.population* disaggregates population data from a administrative boundary vector with population information onto a high-res raster with estimated local population. A urban area vector is used to close small gaps in the population raster in high density urban areas.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.disaggregate.population population_vector=admin_areas population_column=POP_2020 population_raster=pop_raster_2020 urban_vector=urban_areas output=pop_raster_2020_disaggregated

</div>

## <span id="see-also">SEE ALSO</span>

*[r.grow](https://grass.osgeo.org/grass-stable/manuals/r.grow.html), [v.area.weigh](v.area.weigh.html) (addon)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [v.disaggregate.population source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/v.disaggregate.population) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/v.disaggregate.population))

Latest change: Friday Sep 11 10:23:36 2026 in commit: 6aa7d95e69819fd4ff457e0c9b295805428d6791

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
