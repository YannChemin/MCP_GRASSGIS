<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.path*** - Traces paths from starting points following input directions.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [cost surface](keywords.html#cost%20surface)

## SYNOPSIS

<div id="name">

**r.path**  

</div>

**r.path --help**  

<div id="synopsis">

**r.path** \[-**ebcan**\] **input**=*name* **format**=*string* \[**values**=*name*\] \[**raster_path**=*name*\] \[**vector_path**=*name*\] \[**start_coordinates**=*east,north*\[,*east,north*,...\]\] \[**start_points**=*name*\[,*name*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Start bitmask encoded directions from East (e.g., r.terraflow)

**-b**  
Do not break lines (faster for single-direction bitmask encoding)

**-c**  
Copy input cell values on output

**-a**  
Accumulate input values along the path

**-n**  
Count cell numbers along the path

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
Name of input direction

Direction in degrees CCW from east, or bitmask encoded

**format**=*string* **\[required\]**  
Format of the input direction map

Options: *auto, degree, 45degree, bitmask*

Default: *auto*

**auto**: auto-detect direction format

**degree**: degrees CCW from East

**45degree**: degrees CCW from East divided by 45 (e.g. r.watershed directions)

**bitmask**: bitmask encoded directions (e.g. r.cost -b)

**values**=*name*  
Name of input raster values to be used for output

Name of input raster map

**raster_path**=*name*  
Name for output raster path map

Name for output raster map

**vector_path**=*name*  
Name for output vector path map

Name for output vector map

**start_coordinates**=*east,north\[,*east,north*,...\]*  
Coordinates of starting point(s) (E,N)

**start_points**=*name\[,*name*,...\]*  
Name of starting vector points map(s)

Or data source(s) for direct OGR access

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#hydrological-path" class="toc">Hydrological path</a>
  - <a href="#least-cost-path" class="toc">Least-cost path</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.path* traces a path from starting points following input directions. Such a movement direction map can be generated with *[r.walk](r.walk.html)*, *[r.cost](r.cost.html)*, *[r.slope.aspect](r.slope.aspect.html)*, *[r.watershed](r.watershed.html)*, or *[r.fill.dir](r.fill.dir.html)*, provided that the direction is in degrees, measured counterclockwise from east.

Alternatively, bitmask-encoded directions can be provided where each bit position corresponds to a specific neighbour. A path will continue to all neighbours with their bit set. This means a path can split and merge. Such bitmasked directions can be created with the **-b** flag of *[r.cost](r.cost.html)* and *[r.walk](r.walk.html)*.

<div class="code">

    Direction encoding for neighbors of x

      135  90  45          7 8 1
      180  x  360          6 x 2
      225 270 315          5 4 3

      degrees           bit positions
      CCW from East

</div>

A path stops when the direction is zero or negative, indicating a stop point or outlet.

The **output** raster map will show one or more least-cost paths between each user-provided location(s) and the target points (direction ≤ 0). By default, the **output** will be an integer CELL map with the id of the start points along the least cost path, and null cells elsewhere.

With the **-c** (*copy*) flag, the values raster map cell values are copied verbatim along the path. With the **-a** (*accumulate*) flag, the accumulated cell value from the starting point up to the current cell is written on output. With either the **-c** or the **-a** flags, the **raster_path** map is created with the same cell type as the **values** raster map (integer, float or double). With the **-n** (*number*) flag, the cells are numbered consecutively from the starting point to the final point. The **-c**, **-a**, and **-n** flags are mutually incompatible.

The **start_coordinates** parameter consists of map E and N grid coordinates of a starting point. Each x,y pair is the easting and northing (respectively) of a starting point from which a path will be traced following **input** directions. The **start_points** parameter can take multiple vector maps containing additional starting points.

## <span id="notes">NOTES</span>

The directions are recorded as degrees CCW from East, the Knight's move of r.cost and r.walk is considered:

<div class="code">

           112.5     67.5
    157.5  135   90  45   22.5
           180   x   0
    202.5  225  270  315  337.5
           247.5     292.5

</div>

i.e. a cell with the value 135 means the next cell is to the North-West, and a cell with the value 157.5 means that the next cell is to the West-North-West.

## <span id="examples">EXAMPLES</span>

### <span id="hydrological-path">Hydrological path</span>

We are using the full North Carolina sample dataset. First we create the two points from a text file using *[v.in.ascii](v.in.ascii.html)* module (here the text file is CSV and we are using unix here-file syntax with EOF, in GUI just enter the values directly for the parameter input):

<div class="code">

    v.in.ascii input=- output=start format=point separator=comma <<EOF
    638667.15686275,220610.29411765
    638610.78431373,220223.03921569
    EOF

</div>

We need to supply a direction raster map to the *r.path* module. To get these directions, we use the *[r.watershed](r.watershed.html)* module:

<div class="code">

    r.watershed elevation=elev_lid792_1m accumulation=accum drainage=drain_dir

</div>

The directions are categorical and we convert them to degrees using raster algebra:

<div class="code">

    r.mapcalc "drain_deg = if(drain_dir != 0, 45. * abs(drain_dir), null())"

</div>

Now we are ready to extract the drainage paths starting at the two points.

<div class="code">

    r.path input=drain_deg raster_path=drain_path vector_path=drain_path start_points=start

</div>

Before we visualize the result, we set a color table for the elevation we are using and create a shaded relief map:

<div class="code">

    r.colors map=elev_lid792_1m color=elevation
    r.relief input=elev_lid792_1m output=relief

</div>

We visualize the input and output data:

<div class="code">

    d.shade shade=relief color=elev_lid792_1m
    d.vect map=drain_path color=0:0:61 width=4 legend_label="drainage paths"
    d.vect map=start color=none fill_color=224:0:0 icon=basic/circle size=15 legend_label=origins
    d.legend.vect -b

</div>

<div align="center">

[<img src="r_path_with_r_watershed_direction.png" width="300" height="280" alt="drainage using r.watershed" />](r_path_with_r_watershed_direction.png)  
*Figure: Drainage paths from two points where directions from r.watershed were used*

</div>

### <span id="least-cost-path">Least-cost path</span>

We compute bitmask encoded movement directions using *r.walk:*

<div class="code">

    g.region swwake_30m -p

    # create friction map based on land cover
    r.recode input=landclass96 output=friction rules=- << EOF
    1:3:0.1:0.1
    4:5:10.:10.
    6:6:1000.0:1000.0
    7:7:0.3:0.3
    EOF

    # without Knight's move
    r.walk -b elevation=elev_ned_30m friction=friction output=walkcost \
        outdir=walkdir start_coordinates=635576,216485

    r.path input=walkdir start_coordinates=640206,222795 \
        raster_path=walkpath vector_path=walkpath

    # with Knight's move
    r.walk -b -k elevation=elev_ned_30m friction=friction output=walkcost_k \
        outdir=walkdir_k start_coordinates=635576,216485

    r.path input=walkdir_k start_coordinates=640206,222795 \
        raster_path=walkpath_k vector_path=walkpath_k

    # without Knight's move and without bitmask encoding (single direction)
    r.walk elevation=elev_ned_30m friction=friction output=walkcost_s \
        outdir=walkdir_s start_coordinates=635576,216485

    r.path input=walkdir_s start_coordinates=640206,222795 \
        raster_path=walkpath_s vector_path=walkpath_s

</div>

The extracted least-cost path splits and merges on the way from the start point to the stop point (start point for r.walk). Note the gaps in the raster path when using the Knight's move.

<div class="code">

</div>

<div align="center">

[<img src="r_path_with_bitmask.png" width="600" height="274" alt="least cost path using bitmask" />](r_path_with_bitmask.png)  
*Figure: Comparison of shortest paths using single directions and multiple bitmask encoded directions without and with Knight's move*

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.basins.fill](r.basins.fill.html), [r.cost](r.cost.html), [r.fill.dir](r.fill.dir.html), [r.mapcalc](r.mapcalc.html), [r.recode](r.recode.html), [r.terraflow](r.terraflow.html), [r.walk](r.walk.html), [r.watershed](r.watershed.html)*

## <span id="author">AUTHOR</span>

Markus Metz  
Multiple path directions sponsored by [mundialis](https://www.mundialis.de)

## SOURCE CODE

Available at: [r.path source code](https://github.com/OSGeo/grass/tree/main/raster/r.path) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.path))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
