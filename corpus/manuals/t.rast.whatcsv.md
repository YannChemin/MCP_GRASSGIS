<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.whatcsv*** - Sample a space time raster dataset at specific space-time point coordinates from a csv file and write the output to stdout

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [sampling](keywords.html#sampling), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.whatcsv**  

</div>

**t.rast.whatcsv --help**  

<div id="synopsis">

**t.rast.whatcsv** \[-**n**\] **csv**=*name* **strds**=*name* \[**output**=*name*\] \[**where**=*sql_query*\] \[**null_value**=*string*\] \[**separator**=*character*\] **skip**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Output header row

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

**csv**=*name* **\[required\]**  
Name for the output input csv file

**strds**=*name* **\[required\]**  
Name of the input space time raster dataset

**output**=*name*  
Name for the output file or "-" in case stdout should be used

Default: *-*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**null_value**=*string*  
String representing NULL value

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

**skip**=*integer* **\[required\]**  
Number of header lines to skip in the csv file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#data-preparation" class="toc">Data preparation</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast.what* is designed to sample space time raster datasets at specific point coordinates using [r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html) internally. The output of [r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html) is transformed to different output layouts. The output layouts can be specified using the *layout* option.

Three layouts can be specified:

- *row* - Row order, one vector sample point value per row
- *col* - Column order, create a column for each vector sample point of a single time step/raster layer
- *timerow* - Time order, create a column for each time step, this order is the original r.what output, except that the column names are the time stamps

Please have a look at the example to see the supported layouts.

This module is designed to run several instances of r.what to sample subsets of a space time raster dataset in parallel. Several intermediate text files will be created that are merged into a single file at the end of the processing.

Coordinates can be provided as vector map using the *points* option or as comma separated coordinate list with the *coordinates* option.

An output file can be specified using the *output* option. Stdout will be used if no output is specified or if the *output* option is set to "-".

## <span id="examples">EXAMPLES</span>

### <span id="data-preparation">Data preparation</span>

In the following examples we sample a space time raster dataset that contains 4 raster map layers. First we create the STRDS that will be sampled with t.rast.what.

<div class="code">

    g.region s=0 n=80 w=0 e=120 b=0 t=50 res=10

    # Generate data
    r.mapcalc expression="a_1 = 1" -s
    r.mapcalc expression="a_2 = 2" -s
    r.mapcalc expression="a_3 = 3" -s
    r.mapcalc expression="a_4 = 4" -s

    t.create type=strds output=A title="A test" descr="A test"

    t.register -i type=raster input=A maps=a_1,a_2,a_3,a_4 \
        start='1990-01-01' increment="1 month"

</div>

### <span id="example-1">Example 1</span>

The first approach uses text coordinates as input and stdout as output, the layout is one coordinate(point per column:

<div class="code">

    t.rast.what strds=A coordinates="115,36,79,45" layout=col -n

    start|end|115.0000000000;36.0000000000|79.0000000000;45.0000000000
    1990-01-01 00:00:00|1990-02-01 00:00:00|1|1
    1990-02-01 00:00:00|1990-03-01 00:00:00|2|2
    1990-03-01 00:00:00|1990-04-01 00:00:00|3|3
    1990-04-01 00:00:00|1990-05-01 00:00:00|4|4

</div>

### <span id="example-2">Example 2</span>

A vector map layer can be used as input to sample the STRDS. All three available layouts are demonstrated using the vector map for sampling.

<div class="code">

    # First create the vector map layer based on random points
    v.random output=points n=3 seed=1

    # Row layout using a text file as output
    t.rast.what strds=A points=points output=result.txt layout=row -n

    cat result.txt

    115.0043586274|36.3593955783|1990-01-01 00:00:00|1990-02-01 00:00:00|1
    115.0043586274|36.3593955783|1990-02-01 00:00:00|1990-03-01 00:00:00|2
    115.0043586274|36.3593955783|1990-03-01 00:00:00|1990-04-01 00:00:00|3
    115.0043586274|36.3593955783|1990-04-01 00:00:00|1990-05-01 00:00:00|4
    79.6816763826|45.2391522853|1990-01-01 00:00:00|1990-02-01 00:00:00|1
    79.6816763826|45.2391522853|1990-02-01 00:00:00|1990-03-01 00:00:00|2
    79.6816763826|45.2391522853|1990-03-01 00:00:00|1990-04-01 00:00:00|3
    79.6816763826|45.2391522853|1990-04-01 00:00:00|1990-05-01 00:00:00|4
    97.4892579600|79.2347263950|1990-01-01 00:00:00|1990-02-01 00:00:00|1
    97.4892579600|79.2347263950|1990-02-01 00:00:00|1990-03-01 00:00:00|2
    97.4892579600|79.2347263950|1990-03-01 00:00:00|1990-04-01 00:00:00|3
    97.4892579600|79.2347263950|1990-04-01 00:00:00|1990-05-01 00:00:00|4


    # Column layout order using stdout as output
    t.rast.what strds=A points=points layout=col -n

    start|end|115.0043586274;36.3593955783|79.6816763826;45.2391522853|97.4892579600;79.2347263950
    1990-01-01 00:00:00|1990-02-01 00:00:00|1|1|1
    1990-02-01 00:00:00|1990-03-01 00:00:00|2|2|2
    1990-03-01 00:00:00|1990-04-01 00:00:00|3|3|3
    1990-04-01 00:00:00|1990-05-01 00:00:00|4|4|4

    # Timerow layout, one time series per row
    # using the where statement to select a subset of the STRDS
    # and stdout as output
    t.rast.what strds=A points=points \
        where="start_time >= '1990-03-01'" layout=timerow -n

    x|y|1990-03-01 00:00:00;1990-04-01 00:00:00|1990-04-01 00:00:00;1990-05-01 00:00:00
    115.004358627375|36.3593955782903|3|4
    79.681676382576|45.2391522852909|3|4
    97.4892579600048|79.2347263950131|3|4

</div>

## <span id="see-also">SEE ALSO</span>

*[r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html) , [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [t.rast.aggregate.ds](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.ds.html), [t.rast.extract](https://grass.osgeo.org/grass-stable/manuals/t.rast.extract.html), [t.info](https://grass.osgeo.org/grass-stable/manuals/t.info.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.mask](https://grass.osgeo.org/grass-stable/manuals/r.mask.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast.whatcsv source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.whatcsv) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.whatcsv))

Latest change: Friday Feb 20 18:45:23 2026 in commit: 97019d6b5166779ce787eb7767922c1a51ceb4ff

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
