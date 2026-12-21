<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.buffer*** - Creates a buffer around vector features of given type.

## KEYWORDS

[vector](vector.html), [buffer](topic_buffer.html), [area](keywords.html#area), [circle](keywords.html#circle), [geometry](keywords.html#geometry), [line](keywords.html#line), [grow](keywords.html#grow), [shrink](keywords.html#shrink)

## SYNOPSIS

<div id="name">

**v.buffer**  

</div>

**v.buffer --help**  

<div id="synopsis">

**v.buffer** \[-**sct**\] **input**=*name* \[**layer**=*string*\] \[**cats**=*range*\] \[**where**=*sql_query*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**distance**=*float*\] \[**minordistance**=*float*\] \[**angle**=*float*\] \[**column**=*name*\] \[**scale**=*float*\] \[**tolerance**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Make outside corners straight

**-c**  
Do not make caps at the ends of polylines

**-t**  
Transfer categories and attributes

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
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area*

Default: *point,line,area*

**output**=*name* **\[required\]**  
Name for output vector map

**distance**=*float*  
Buffer distance along major axis in map units

**minordistance**=*float*  
Buffer distance along minor axis in map units

**angle**=*float*  
Angle of major axis in degrees

Default: *0*

**column**=*name*  
Name of column to use for buffer distances

**scale**=*float*  
Scaling factor for attribute column values

Default: *1.0*

**tolerance**=*float*  
Maximum distance between theoretical arc and polygon segments as multiple of buffer (default 0.01)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#corner-settings" class="toc">Corner settings</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#buffer-around-input-lines" class="toc">Buffer around input lines</a>
  - <a href="#circles-around-input-points" class="toc">Circles around input points</a>
  - <a href="#circles-around-input-points-with-attribute-transfer" class="toc">Circles around input points with attribute transfer</a>
  - <a href="#buffer-around-input-areas" class="toc">Buffer around input areas</a>
  - <a href="#buffer-inside-input-areas" class="toc">Buffer inside input areas</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.buffer* creates a buffer around features of given **type**, which have a category in the given **layer**. The **tolerance** controls the number of vector segments being generated (the smaller the value, the more vector segments are generated).

## <span id="notes">NOTES</span>

Internal buffers for areas can be generated with negative distance values ("inward buffer" or "negative buffer" or "shrinking").

*v.buffer* fusions the geometries of buffers by default. Categories and attribute table will not be transferred (this would not make sense as one buffer geometry can be the result of many different input geometries). To transfer the categories and attributes the user can set the **-t** flag. This will result in buffers being cut up where buffers of individual input geometries overlap. Each part that is the result of overlapping buffers of multiple geometries will have multiple categories corresponding to those geometries, and multiple buffer areas can have the same category. The buffer for the input feature with category X can thus be retrieved by selecting all buffer areas with category X (see example below).

Buffers for lines and areas are generated using the algorithms from the GEOS library.

*For advanced users:* the built-in buffer algorithm is no longer used, as we use GEOS instead. If GRASS was not compiled with GEOS support or the [environmental variable](variables.html) `GRASS_VECTOR_BUFFER` is defined, then GRASS generates buffers using the built-in buffering algorithm (which is still buggy for some input data).

The options **minordistance**, **angle**, **tolerance** are kept for backward compatibility and have no effect with GEOS buffering.

### <span id="corner-settings">Corner settings</span>

The following vector line related corners (also called "cap") exist:

- no cap:       <img src="v_buffer_no_cap.png" data-valign="middle" alt="line buffer: no cap" />
- rounded cap: <img src="v_buffer_rounded_cap.png" data-valign="middle" alt="line buffer: rounded cap" />
- square cap: <img src="v_buffer_square_cap.png" data-valign="middle" alt="line buffer: square cap" />

By default *v.buffer* creates rounded buffers (blue color on figure below):

![](v_buffer_line.png)

Straight corners with caps are created using the **-s** flag (red color on the figure below), while the **-c** flag doesn't make caps at the ends of polylines (green color on the figure below):

![](v_buffer_line_s.png) ![](v_buffer_line_c.png)

With a point vector map as input data, square buffers are created instead of round buffers by using the **-s** flag.

![](v_buffer_point_s.png)

## <span id="examples">EXAMPLES</span>

All examples are based on the North Carolina sample dataset.

### <span id="buffer-around-input-lines">Buffer around input lines</span>

<div class="code">

    v.buffer input=roadsmajor output=roadsmajor_buffer type=line distance=100

</div>

<img src="v_buffer_lines.png" data-border="1" />  
Buffer of 100m along the "roadsmajor" lines (map subset, original center line shown in black)

### <span id="circles-around-input-points">Circles around input points</span>

<div class="code">

    v.buffer input=hospitals output=hospitals_circled type=point distance=2000

</div>

<img src="v_buffer_points.png" data-border="1" />  
Buffer of 2000m around the "hospitals" points (map subset, original points shown in black, new area centroids in red)

### <span id="circles-around-input-points-with-attribute-transfer">Circles around input points with attribute transfer</span>

<div class="code">

    v.buffer input=hospitals output=hospitals_circled type=point distance=1000 -t

    # display buffer around hospital with category 36,
    # this buffer is composed of several areas:
    d.vect map=hospitals_circled type=area layer=1 cats=36
    # extract this buffer, dissolving boundaries
    v.extract in=hospitals_circled output=hospital_36_circled layer=1 cats=36 -d

</div>

### <span id="buffer-around-input-areas">Buffer around input areas</span>

<div class="code">

    v.buffer input=lakes output=lakes_buffer type=area distance=100

</div>

<img src="v_buffer_areas.png" data-border="1" />  
Buffer of 100m around the "lakes" polygons (map subset, original areas shown in black)

### <span id="buffer-inside-input-areas">Buffer inside input areas</span>

In this example, an internal buffer ("inward buffer" or "negative buffer") is generated using a negative **distance** value:

<div class="code">

    v.buffer input=lakes output=lakes_buffer type=area distance=-50

</div>

<img src="v_buffer_areas_int.png" data-border="1" />  
Internal buffer of 50m inside the "lakes" polygons (map subset, original areas shown in black)  
Not all features are buffered, only the polygons that allow creation inside a topological cleaned polygon.

## <span id="references">REFERENCES</span>

- [GEOS Library](https://trac.osgeo.org/geos)

## <span id="see-also">SEE ALSO</span>

*[r.buffer](r.buffer.html), [v.parallel](v.parallel.html), [v.extract](v.extract.html), [v.type](v.type.html), [v.patch](v.patch.html), [v.db.connect](v.db.connect.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek  
Rewritten by Rosen Matev (with support through the Google Summer of Code program 2008)  
Rewritten by Markus Metz (2011, 2012)

## SOURCE CODE

Available at: [v.buffer source code](https://github.com/OSGeo/grass/tree/main/vector/v.buffer) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.buffer))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
