<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.vect.import*** - Imports a space time vector dataset from a GRASS specific archive file.

## KEYWORDS

[temporal](temporal.html), [import](topic_import.html), [vector](keywords.html#vector), [time](keywords.html#time), [create project](keywords.html#create%20project)

## SYNOPSIS

<div id="name">

**t.vect.import**  

</div>

**t.vect.import --help**  

<div id="synopsis">

**t.vect.import** \[-**eoc**\] **input**=*name* **output**=*name* \[**basename**=*string*\] **directory**=*name* \[**title**=*string*\] \[**description**=*string*\] \[**project**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Extend project extents based on new dataset

**-o**  
Override projection check (use current projects's CRS)

Assume that the dataset has same coordinate reference system as the current project

**-c**  
Create the project specified by the "project" parameter and exit. Do not import the space time vector datasets.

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
Name of input file

**output**=*name* **\[required\]**  
Name of the output space time vector dataset

**basename**=*string*  
Basename of the new generated output maps

A numerical suffix separated by an underscore will be attached to create a unique identifier

**directory**=*name* **\[required\]**  
Path to the extraction directory

**title**=*string*  
Title of the new space time dataset

**description**=*string*  
Description of the new space time dataset

**project**=*string*  
Create a new project (location) and import the data into it. Do not run this module in parallel or interrupt it when a new project should be created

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

*t.vect.import* imports a space time vector dataset archive that was exported with [t.vect.export](t.vect.export.html).

## <span id="notes">NOTES</span>

Optionally a base map name can be provided to avoid that existing vector maps are overwritten by the map names that are used in the STRDS archive.

The **directory** is used as work directory in case of import but can also be used as a data directory when using GML for the data exchange.

## <span id="example">EXAMPLE</span>

In this example, five vector maps are created and registered in a single space time vector dataset named *random_locations*. Each vector map represents random locations within the boundary of the state taken at 1 month intervals. The space time dataset is then exported and re-imported.

<div class="code">

    db.connect -d

    for i in `seq 1 5` ; do
        v.random output=map_$i n=500 restrict=boundary_state@PERMANENT
        echo map_$i >> map_list.txt
    done

    t.create type=stvds temporaltype=absolute \
             output=random_locations \
             title="Random locations" \
             description="Vector test dataset with random locations"

    t.register -i type=vector input=random_locations \
               file=map_list.txt start="2012-01-01" increment="1 months"

    t.vect.list random_locations

    t.vect.export input=random_locations output=random_locations.tar.gz \
                  compression=gzip

    t.vect.import input=random_locations.tar.gz output=new_random_locations \
                  basename=new_map directory=/tmp

    t.vect.list new_random_locations
    id|name|layer|mapset|start_time|end_time
    new_map_1@user1|new_map_1|None|user1|2012-01-01 00:00:00|2012-02-01 00:00:00
    new_map_2@user1|new_map_2|None|user1|2012-02-01 00:00:00|2012-03-01 00:00:00
    new_map_3@user1|new_map_3|None|user1|2012-03-01 00:00:00|2012-04-01 00:00:00
    new_map_4@user1|new_map_4|None|user1|2012-04-01 00:00:00|2012-05-01 00:00:00
    new_map_5@user1|new_map_5|None|user1|2012-05-01 00:00:00|2012-06-01 00:00:00

</div>

## <span id="see-also">SEE ALSO</span>

*[t.vect.export](t.vect.export.html), [t.create](t.create.html), [t.info](t.info.html), [v.in.ogr](v.in.ogr.html), [v.pack](v.pack.html), [t.rast.import](t.rast.import.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.vect.import source code](https://github.com/OSGeo/grass/tree/main/temporal/t.vect.import) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.vect.import))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
