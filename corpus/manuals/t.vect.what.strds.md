<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.vect.what.strds*** - Stores raster map values at spatial and temporal positions of vector points as vector attributes.

## KEYWORDS

[temporal](temporal.html), [sampling](topic_sampling.html), [vector](keywords.html#vector), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.vect.what.strds**  

</div>

**t.vect.what.strds --help**  

<div id="synopsis">

**t.vect.what.strds** **input**=*name* **strds**=*name* \[**column**=*string*\] **method**=*string* \[**where**=*sql_query*\] \[**t_where**=*sql_query*\] \[**sampling**=*name*\[,*name*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of the input space time vector dataset

**strds**=*name* **\[required\]**  
Name of the input space time raster dataset

**column**=*string*  
Name of the vector column to be created and to store sampled raster values

The use of a column name forces t.vect.what.rast to sample only values from the first map found in an interval. Otherwise the raster map names are used as column names

**method**=*string* **\[required\]**  
Aggregate operation to be performed on the raster maps

Options: *disabled, average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis*

Default: *disabled*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**t_where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**sampling**=*name\[,*name*,...\]*  
The method to be used for sampling the input dataset

Options: *start, during, overlap, contain, equal, follows, precedes*

Default: *start*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *t.vect.what.strds* samples a space time raster dataset (STRDS) at the spatio-temporal locations of a space time vector dataset (STVDS).

## <span id="example">EXAMPLE</span>

The example is based on the space time vector dataset "precip_stations@climate_2009_2012" created in the [t.vect.observe.strds](t.vect.observe.strds.html) example. In the example below, the module fills the new column "new_temp" with values extracted from the "tempmean_monthly" space time raster dataset:

<div class="code">

    t.vect.what.strds input=precip_stations@climate_2009_2012 \
                      strds=tempmean_monthly@climate_2009_2012 \
                      column=new_temp method=average

</div>

## <span id="see-also">SEE ALSO</span>

*[r.univar](r.univar.html), [v.univar](v.univar.html), [v.what.rast](v.what.rast.html), [v.what.rast3](v.what.rast3.html), [v.what.strds](v.what.strds.html), [v.what.vect](v.what.vect.html), [t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.vect.what.strds source code](https://github.com/OSGeo/grass/tree/main/temporal/t.vect.what.strds) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.vect.what.strds))

Latest change: Saturday Oct 10 18:06:57 2026 in commit: 8f7506115d6125bf18f9edd87a39d4b7cbee59b7

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
