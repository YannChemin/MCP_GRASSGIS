<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.ascii*** - Creates a vector map from an ASCII points file or ASCII vector file.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [ASCII](keywords.html#ASCII), [level1](keywords.html#level1), [area](keywords.html#area), [line](keywords.html#line), [point](keywords.html#point)

## SYNOPSIS

<div id="name">

**v.in.ascii**  

</div>

**v.in.ascii --help**  

<div id="synopsis">

**v.in.ascii** \[-**zentbri**\] **input**=*name* **output**=*name* \[**format**=*string*\] \[**separator**=*character*\] \[**text**=*character*\] \[**skip**=*integer*\] \[**columns**=*string*\] \[**x**=*integer*\] \[**y**=*integer*\] \[**z**=*integer*\] \[**cat**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Create 3D vector map

**-e**  
Create a new empty vector map and exit. Nothing is read from input.

**-n**  
Do not expect a header when reading in standard format

**-t**  
Do not create table in points mode

**-b**  
Do not build topology

Do not build topology in points mode

**-r**  
Only import points falling within current region (points mode)

**-i**  
Ignore broken line(s) in points mode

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
Name of input file to be imported

'-' for standard input

**output**=*name* **\[required\]**  
Name for output vector map

**format**=*string*  
Input file format

Options: *point, standard*

Default: *point*

**point**: simple x,y\[,z\] list

**standard**: GRASS vector ASCII format

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

**text**=*character*  
Text delimiter

Special characters: doublequote, singlequote, none

**skip**=*integer*  
Number of header lines to skip at top of input file (points mode)

Default: *0*

**columns**=*string*  
Column definition in SQL style (points mode)

For example: 'x double precision, y double precision, cat int, name varchar(10)'

**x**=*integer*  
Number of column used as x coordinate (points mode)

First column is 1

Default: *1*

**y**=*integer*  
Number of column used as y coordinate (points mode)

First column is 1

Default: *2*

**z**=*integer*  
Number of column used as z coordinate (points mode)

First column is 1. If 0, z coordinate is not used

Default: *0*

**cat**=*integer*  
Number of column used as category (points mode)

First column is 1. If 0, unique category is assigned to each row and written to new column 'cat'

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#import-of-files-without-category-column" class="toc">Import of files without category column</a>
  - <a href="#importing-from-a-spreadsheet" class="toc">Importing from a spreadsheet</a>
  - <a href="#import-of-sexagesimal-degree-(degree,-minutes,-seconds,-dms)" class="toc">Import of sexagesimal degree (degree, minutes, seconds, DMS)</a>
  - <a href="#importing-only-selected-columns" class="toc">Importing only selected columns</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1a)---standard-format-mode" class="toc">Example 1a) - standard format mode</a>
  - <a href="#example-1b)---standard-format-mode" class="toc">Example 1b) - standard format mode</a>
  - <a href="#example-2---point-format-mode" class="toc">Example 2 - point format mode</a>
  - <a href="#example-3---point-format-mode" class="toc">Example 3 - point format mode</a>
  - <a href="#example-4---point-format-mode---csv-table" class="toc">Example 4 - point format mode - CSV table</a>
  - <a href="#example-5---point-format-mode" class="toc">Example 5 - point format mode</a>
  - <a href="#example-6---point-format-mode" class="toc">Example 6 - point format mode</a>
  - <a href="#example-7---point-format-mode" class="toc">Example 7 - point format mode</a>
  - <a href="#example-8---point-format-mode" class="toc">Example 8 - point format mode</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.ascii* converts a vector map in [GRASS ASCII vector format](vectorascii.html) to a vector map in binary format. The module may import two formats:

- **standard** contains all data types, each coordinate on one row
- **point** (default) reads only points, each point defined on one row. Values are separated by a user-definable delimiter. If the **columns** option is not defined, default names are used. It is possible to specify the column order for the x,y,z coordinates and category values.

*[v.out.ascii](v.out.ascii.html)* performs the function of *v.in.ascii* in reverse; i.e., it converts vector maps in binary format to GRASS ASCII vector format. These two companion programs are useful both for importing and exporting vector maps between GRASS and other software, and for transferring data between machines.

## <span id="notes">NOTES</span>

The input is read from the file specified by the **input** option or from standard input.

The field separator may be a character, the word '`tab`' (or '`\t`') for tab, '`space`' (or ' ') for a blank, or '`comma`' (or ',') for a comma.

An attribute table is only created if it is needed, i.e. when at least one attribute column is present in the input file besides geometry columns. The attribute column will be auto-scanned for type, but may be explicitly declared along with the geometry columns using the **columns** parameter.

Use the **-z** flag to convert ASCII data into a 3D vector map.

In special cases of data import, such as the import of large LIDAR datasets (millions of data points), it may be necessary to disable topology support (vector level 1) due to memory constraints. This is done with the **-b** flag. As only very few vector modules support points data processing at vector level 1, usually topology is required (vector level 2). Therefore it is recommended that the user first try to import the data without creating a database (the **-t** flag) or within a subregion (the **-r** flag) before resorting to the disabling of topology.

If old version is requested, the **output** files from *[v.out.ascii](v.out.ascii.html)* is placed in the `$LOCATION/$MAPSET/dig_ascii/` and `$LOCATION/$MAPSET/dig_att` directory.

### <span id="import-of-files-without-category-column">Import of files without category column</span>

If the input file does not contain a category column, there is the possibility to auto-generate these IDs (categories). To automatically add an additional column named 'cat', the **cat** parameter must be set to the virtual column number 0 (`cat=0`). This is the default action if the **cat** parameter is not set.

### <span id="importing-from-a-spreadsheet">Importing from a spreadsheet</span>

Data may be imported from many spreadsheet programs by saving the spreadsheet as a comma separated variable (.csv) text file, and then using the **separator=','** or **separator=comma** option with *v.in.ascii* in **points** mode. If the input file contains any header lines, such as column headings, the **skip** parameter should be used. These skipped header lines will be written to the map's history file for later reference (read with `v.info -h`). The skip option only works in **points** mode.

Any line starting with the hash character ('`#`') will be treated as a comment and skipped completely if located in the main data file. If located in the header, as defined by the **skip** parameter, it will be treated as a header line and written to the history file.

### <span id="import-of-sexagesimal-degree-(degree,-minutes,-seconds,-dms)">Import of sexagesimal degree (degree, minutes, seconds, DMS)</span>

The import of DMS formatted degrees is supported (in this case no sign but N/S, E/W characters are used to indicate the hemispheres). While the positions are internally translated into decimal degrees during the import, the original DMS values are maintained in the attribute table. This requires both the latitude and the longitude columns to be defined as `varchar()`, not as numbers. A warning will be issued which can be ignored. See [GRASS ASCII vector format specification](vectorascii.html) for details.

### <span id="importing-only-selected-columns">Importing only selected columns</span>

Although *v.in.ascii* doesn't have an option to specify which columns should be imported, you can use a shell filter to achieve the same effect, e.g.:

<div class="code">

    # Print out the column number for each field, supposing the file has a header
    head -1 input_file | tr '<the_field_separator_character>' '\n' | cat -n
    # From the listing, select the columns you want and feed them to v.in.ascii
    # use input=- to read from stdin
    cut -d<the_field_separator_character> -f<comma-separated_list_of_columns> input_file | v.in.ascii in=- <your_options>

</div>

## <span id="examples">EXAMPLES</span>

### <span id="example-1a)---standard-format-mode">Example 1a) - standard format mode</span>

Sample ASCII polygon vector map for 'standard' format mode. The two areas will be assigned categories 20 and 21. For details on the structure of standard format data files see the second reference at the bottom of this page.

<div class="code">

    echo "ORGANIZATION: GRASS Development Team
    DIGIT DATE:   1/9/2005
    DIGIT NAME:   -
    MAP NAME:     test
    MAP DATE:     2005
    MAP SCALE:    10000
    OTHER INFO:   Test polygons
    ZONE:  0
    MAP THRESH:   0.500000
    VERTI:
    B  6
     5958812.48844435 3400828.84221011
     5958957.29887089 3400877.11235229
     5959021.65906046 3400930.7458436
     5959048.47580612 3400973.65263665
     5959069.92920264 3401032.64947709
     5958812.48844435 3400828.84221011
    C  1 1
     5958952.42189184 3400918.23126419
     1 20
    B  4
     5959010.9323622 3401338.36037757
     5959096.7459483 3401370.54047235
     5959091.38259917 3401450.99070932
     5959010.9323622 3401338.36037757
    C  1 1
     5959063.08352122 3401386.98533277
     1 21" | v.in.ascii in=- format=standard output=test_polygons

</div>

### <span id="example-1b)---standard-format-mode">Example 1b) - standard format mode</span>

Sample ASCII 3D line vector map for 'standard' format mode with simplified input (note the space field separator). Note the **-z** flag indicating 3D vector input, and the **-n** flag indicating no vector header should be expected from the input file. The first line in this example specifies that the line (L) has 5 vertices and 1 category. The last line specifies the layer (1) and the category value (321).

<div class="code">

    echo "L 5 1
    591336 4927369 1224
    594317 4925341 1292
    599356 4925162 1469
    602396 4926653 1235
    607524 4925431 1216
    1 321 " | v.in.ascii -zn in=- out=line3d format=standard

</div>

This can be used to create a vector line of a GPS track: the GPS points have to be stored into a file with a preceding 'L' and the number of points (per line).

### <span id="example-2---point-format-mode">Example 2 - point format mode</span>

Generate a 2D points vector map 'coords.txt' as ASCII file:

<div class="code">

    1664619|5103481
    1664473|5095782
    1664273|5101919
    1663427|5105234
    1663709|5102614

</div>

Import into GRASS:

<div class="code">

    v.in.ascii input=coords.txt output=mymap

</div>

As the **cat** option is set to 0 by default, an extra column 'cat' containing the category numbers will be auto-generated.

### <span id="example-3---point-format-mode">Example 3 - point format mode</span>

Generate a 2D points vector map 'points.dat' as ASCII file:

<div class="code">

    1|1664619|5103481|studna
    2|1664473|5095782|kadibudka
    3|1664273|5101919|hruska
    4|1663427|5105234|mysi dira
    5|1663709|5102614|mineralni pramen

</div>

Import into GRASS:

<div class="code">

    cat points.dat | v.in.ascii in=- out=mypoints x=2 y=3 cat=1 \
        columns='cat int, x double precision, y double precision, label varchar(20)'

</div>

The module is reading from standard input, using the default '\|' (pipe) delimiter.

### <span id="example-4---point-format-mode---csv-table">Example 4 - point format mode - CSV table</span>

Import of a 3D points CSV table ('points3d.csv') with attributes:

<div class="code">

    "num","X","Y","Z","T"
    1,2487491.643,5112118.33,120.5,18.62
    2,2481985.459,5109162.78,123.9,18.46
    3,2478284.289,5105331.04,98.3,19.61

</div>

Import into GRASS:

<div class="code">

    # import: skipping the header line, categories generated automatically,
    # column names defined with type:
    v.in.ascii -z in=points3d.csv out=mypoints3D separator=comma \
      columns="num integer, x double precision, y double precision, z double precision, temp double precision" \
      x=2 y=3 z=4 skip=1
    # verify column types
    v.info -c mypoints3D
    # verify table content
    v.db.select mypoints3D

</div>

### <span id="example-5---point-format-mode">Example 5 - point format mode</span>

Generating a 3D points vector map from DBMS (idcol must be an integer column):  

<div class="code">

    echo "select east,north,elev,idcol from mytable" | db.select -c | v.in.ascii in=- -z out=mymap

</div>

With **in=-**, the module is reading from standard input, using the default '\|' (pipe) delimiter.  
The import works for 2D maps as well (no elev column and no '-z' flag).

### <span id="example-6---point-format-mode">Example 6 - point format mode</span>

Generate a 3D points vector map 'points3d.dat' with attributes as ASCII file:

<div class="code">

    593493.1|4914730.2|123.1|studna|well
    591950.2|4923000.5|222.3|kadibudka|outhouse
    589860.5|4922000.0|232.3|hruska|pear
    590400.5|4922820.8|143.2|mysi dira|mouse hole
    593549.3|4925500.7|442.6|mineralni pramen|mineral spring
    600375.7|4925235.6|342.2|kozi stezka|goat path

</div>

Import into GRASS:

<div class="code">

    #As the 'cat' option is set to 0 by default, an extra column 'cat'
    #containing the IDs will be auto-generated (no need to define that):
    cat points3d.dat | v.in.ascii in=- -z z=3 cat=0 out=mypoints3D \
        columns='x double precision, y double precision, z double precision, \
        label_cz varchar(20), label_en varchar(20)'
    v.info -c mypoints3D
    v.info mypoints3D

</div>

### <span id="example-7---point-format-mode">Example 7 - point format mode</span>

Generate points file by clicking onto the map:

<div class="code">

    #For LatLong projects:
    d.where -d -l | awk '{printf "%f|%f|point\n", $1, $2}' | v.in.ascii in=- out=points \
        columns='x double precision, y double precision, label varchar(20)'

    #For other projections:
    d.where | awk '{printf "%f|%f|point\n", $1, $2}' | v.in.ascii in=- out=points \
        columns='x double precision, y double precision, label varchar(20)'

</div>

The 'point' string (or some similar entry) is required to generate a database table. When simply piping the coordinates (and optionally height) without additional column(s) into *v.in.ascii*, only the vector map geometry will be generated.

### <span id="example-8---point-format-mode">Example 8 - point format mode</span>

Convert ground control points into vector points:

<div class="code">

    cat $MAPSET/group/$GROUP/POINTS | v.in.ascii in=- out=$GROUP_gcp separator=space skip=3 \
        col='x double precision, y double precision, x_target double precision, \
        y_target double precision, ok int'

</div>

## <span id="references">REFERENCES</span>

[SQL command notes](sql.html) for creating databases,  
[GRASS ASCII vector format](vectorascii.html) specification

## <span id="see-also">SEE ALSO</span>

*[db.execute](db.execute.html), [r.in.ascii](r.in.ascii.html), [r.in.poly](r.in.poly.html), [r.in.xyz](r.in.xyz.html), [v.build](v.build.html), [v.build.polylines](v.build.polylines.html), [v.centroids](v.centroids.html), [v.clean](v.clean.html), [v.db.connect](v.db.connect.html), [v.import](v.import.html), [v.info](v.info.html), [v.in.lines](v.in.lines.html), [v.in.mapgen](v.in.mapgen.html), [v.out.ascii](v.out.ascii.html)*

## <span id="authors">AUTHORS</span>

Michael Higgins, U.S.Army Construction Engineering Research Laboratory  
James Westervelt, U.S.Army Construction Engineering Research Laboratory  
Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.in.ascii source code](https://github.com/OSGeo/grass/tree/main/vector/v.in.ascii) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.in.ascii))

Latest change: Wednesday Sep 23 22:27:06 2026 in commit: b1c85aeae3498d86b4b3bee25866d859ccaaaad8

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
