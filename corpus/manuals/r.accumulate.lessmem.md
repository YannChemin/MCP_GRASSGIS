<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.accumulate.lessmem*** - Calculates weighted flow accumulation, stream networks, and the longest flow path using a flow direction map.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [watershed](keywords.html#watershed)

## SYNOPSIS

<div id="name">

**r.accumulate.lessmem**  

</div>

**r.accumulate.lessmem --help**  

<div id="synopsis">

**r.accumulate.lessmem** \[-**nac**\] **direction**=*name* **format**=*string* \[**weight**=*name*\] \[**input_accumulation**=*name*\] \[**input_subaccumulation**=*name*\] \[**accumulation**=*name*\] \[**subaccumulation**=*name*\] \[**threshold**=*float*\] \[**stream**=*name*\] \[**coordinates**=*east,north*\[,*east,north*,...\]\] \[**id**=*integer*\[,*integer*,...\]\] \[**outlet**=*name*\] \[**outlet_layer**=*string*\] \[**outlet_id_column**=*name*\] \[**id_column**=*name*\] \[**longest_flow_path**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Use negative flow accumulation for likely underestimates

**-a**  
Calculate accumulated longest flow paths

**-c**  
Delineate streams across confluences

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

**direction**=*name* **\[required\]**  
Name of input direction map

**format**=*string* **\[required\]**  
Format of input direction map

Options: *auto, degree, 45degree*

Default: *auto*

**auto**: auto-detect direction format

**degree**: degrees CCW from East

**45degree**: degrees CCW from East divided by 45 (e.g. r.watershed directions)

**weight**=*name*  
Name of input flow weight map

**input_accumulation**=*name*  
Name of input weighted flow accumulation map

**input_subaccumulation**=*name*  
Name of input flow subaccumulation map

**accumulation**=*name*  
Name for output weighted flow accumulation map

**subaccumulation**=*name*  
Name for output weighted flow subaccumulation map

**threshold**=*float*  
Minimum flow accumulation for streams

**stream**=*name*  
Name for output stream vector map

**coordinates**=*east,north\[,*east,north*,...\]*  
Coordinates of longest flow path outlet point

**id**=*integer\[,*integer*,...\]*  
ID for longest flow path

**outlet**=*name*  
Name of input outlet vector map for longest flow path

Or data source for direct OGR access

**outlet_layer**=*string*  
Layer number or name for outlet points

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**outlet_id_column**=*name*  
Name of longest flow path ID column in outlet vector map

**id_column**=*name*  
Name for output longest flow path ID column

**longest_flow_path**=*name*  
Name for output longest flow path vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#flow-accumulation" class="toc">Flow accumulation</a>
  - <a href="#stream-network-delineation" class="toc">Stream network delineation</a>
  - <a href="#longest-flow-path-calculation" class="toc">Longest flow path calculation</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#flow-accumulation" class="toc">Flow accumulation</a>
  - <a href="#stream-network-delineation" class="toc">Stream network delineation</a>
  - <a href="#longest-flow-path-calculation" class="toc">Longest flow path calculation</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.accumulate.lessmem* calculates weighted flow accumulation, stream networks, and the longest flow path using a flow direction map. It is a modified version of *r.accumulate* and requires less memory. It can be slower than *r.accumulate* because of heavy bit operations.

## <span id="notes">NOTES</span>

### <span id="flow-accumulation">Flow accumulation</span>

Unlike *r.watershed*, *r.accumulate.lessmem* does not require the elevation data to calculate weighted flow accumulation. Instead, this module only uses a flow direction map to trace and accumulate the amount of flow draining through and including each cell.

With **-n** flag, the module will count the number of upstream cells plus one and convert it to the negative if any upstream cells are likely to receive flow from outside the computational region (flow direction edges). Negative values identify cells with likely underestimates because not all upstream cells were accounted for. Since raster map **weight** may contain negative flow weights, **-n** flag is not compatible with **weight** option. Running the module twice with and without **-n** flag and **weight** option may be useful in this specific case.

The module recognizes two different formats of the flow direction map:

<div align="center">

![degree](r_accumulate_formats.png)

</div>

Since the module does not use elevation data (i.e., slope), flow accumulation is calculated by single flow direction (SFD) routing and may not be comparable to the result from multiple flow direction (MFD) routing.

The module requires flow accumulation for any output, so it will internally accumulate flows every time it runs unless **input_accumulation** option is provided to save computational time by not repeating this process. In this case, it is important to use flow accumulation consistent with the flow direction map (e.g., **accumulation** output from this module).

### <span id="stream-network-delineation">Stream network delineation</span>

With **stream** and **threshold** options, the module will delineate stream networks with the minimum flow accumulation for stream generation. A **weight** input map may be used with **threshold**. Delineated stream lines are split at confluences.

With **-c** flag, stream lines are delineated across confluences and may overlap with other stream lines that share the same downstream outlet.

With **input_subaccumulation** option, streams will be delineated as if there are no incoming flows from upstream subwatersheds defined by subaccumulation. This option is useful when you want to delineate streams completely contained inside a subwatershed without considering the main channel coming from outside the subwatershed (e.g., surface runoff within subwatersheds).

### <span id="longest-flow-path-calculation">Longest flow path calculation</span>

With **longest_flow_path** option, the module will create a longest flow path vector map for outlet points specified by **coordinates** and/or **outlet** with **outlet_layer** option. By default, longest flow paths will be created as if there were subwatersheds at the outlets by calculating the subaccumulation map. Downstream longest flow paths will never traverse through upstream outlets. With **-a** flag, longest flow paths will be created in an accumulated manner resulting in an overlap between downstream and upstream longest flow paths.

You can assign unique IDs to longest flow paths using **id** (with **coordinates**) and/or **outlet_id_column** (with **outlet**). Assigning IDs also requires **id_column** option to specify the output column name for the IDs in the **longest_flow_path** vector map. The **outlet_id_column** specifies a column in the **outlet** vector map that contains unique IDs to be copied over to the **id_column** column in the output map. This column must be of integer type.

## <span id="examples">EXAMPLES</span>

These examples use the North Carolina sample dataset.

### <span id="flow-accumulation">Flow accumulation</span>

Calculate flow accumulation using *r.watershed* and *r.accumulate.lessmem*:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate positive flow accumulation and drainage directions using r.watershed
    # for comparison, use -s (SFD)
    r.watershed elevation=elevation accumulation=flow_accum drainage=drain_directions -s -a

    # calculate flow accumulation using r.accumulate
    r.accumulate direction=drain_directions accumulation=flow_accum_new

    # copy color table
    r.colors map=flow_accum_new raster=flow_accum

    # check difference betwen flow_accum and flow_accum_new
    r.mapcalc expression="accum_diff=if(flow_accum-flow_accum_new, flow_accum-flow_accum_new, null())"

</div>

![](r_accumulate_nc_example.png)

For some reaon, there are slight differences between the two output maps.

![](r_watershed_nc_example.png)

The yellow and purple cells show the difference raster map (*accum_diff*). The red arrows and numbers represent drainage directions (*drain_directions*) and flow accumulation (*flow_accum* from *r.watershed*), respectively. Note that some cells close to headwater cells are assigned 1 even if they are located downstream of other cells.

![](r_accumulate_nc_comparison.png)

For comparison, these numbers show the new flow accumulation (*flow_accum_new* from *r.accumulate.lessmem*). The same cells are properly accumulated from the headwater cells.

### <span id="stream-network-delineation">Stream network delineation</span>

Calculate flow accumulation and delineate stream networks at once:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate positive flow accumulation and drainage directions using r.watershed
    # for comparison, use -s (SFD)
    r.watershed elevation=elevation accumulation=flow_accum drainage=drain_directions -s -a

    # use r.accumulate to create flow_accum_new and streams_new at once
    r.accumulate direction=drain_directions accumulation=flow_accum_new threshold=50000 \
        stream=streams_new

    # or delineate stream networks only without creating an accumulation map
    r.accumulate direction=drain_directions threshold=50000 stream=streams_new_only

    # use r.stream.extract, elevation, and flow_accum to delineate stream networks
    r.stream.extract elevation=elevation accumulation=flow_accum threshold=50000 \
        stream_vector=streams_extract direction=drain_directions_extract

</div>

![](r_accumulate_nc_stream_example.png)

In this example, *r.accumulate.lessmem* and *r.stream.extract* produced slightly different stream networks where the flow turns 90 degrees or there are multiple downstream cells with the same elevation. The following figure shows an example where the *streams* (red from *r.stream.extract*) and *streams_new* (blue from *r.accumulate.lessmem*) vector maps present different stream paths. The numbers show cell elevations (*elevation* map), and the yellow (*drain_directions* map) and green (*drain_directions_2* map) arrows represent flow directions generated by *r.watershed* with **-s** flag and *r.stream.extract*, respectively. Note that the two flow direction maps are different.

![](r_accumulate_nc_stream_comparison.png)

### <span id="longest-flow-path-calculation">Longest flow path calculation</span>

Create the longest flow path for one outlet:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate drainage directions using r.watershed
    r.watershed elevation=elevation drainage=drain_directions -s -a

    # delineate watershed
    r.water.outlet input=drain_directions output=basin coordinates=642455,222614

    # calculate longest flow path
    r.accumulate direction=drain_directions lfp=lfp coordinates=642455,222614

</div>

![](r_accumulate_nc_lfp_example_single.png)

Note that there can be more than one longest flow path when multiple paths have the same flow length. In fact, the above example produces two lines with the same length.

![](r_accumulate_nc_lfp_example_single_warning.png)

There are different ways to calculate multiple longest flow paths in one run:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate drainage directions using r.watershed
    r.watershed elevation=elevation drainage=drain_directions -s -a

    # calculate longest flow paths at two outlets
    r.accumulate direction=drain_directions lfp=lfp coordinates=642455,222614,642314,222734

    # calculate longest flow paths at two outlets and assign IDs
    r.accumulate direction=drain_directions lfp=lfp_w_id coordinates=642455,222614,642314,222734 \
        id=1,2 id_column=lfp_id

    # calculate longest flow paths at all points in the outlets map
    r.accumulate direction=drain_directions lfp=lfp_at_outlets outlet=outlets

    # calculate longest flow paths at all points in the outlets map and assign IDs using a column \
    # in this map
    r.accumulate direction=drain_directions lfp=lfp_at_outlets_w_id outlet=outlets \
        id_column=lfp_id outlet_id_column=outlet_id

    # calculate longest flow paths at given coordinates and all points in the outlets map and \
    # assign IDs
    r.accumulate direction=drain_directions lfp=lfp_multi_w_id \
        coordinates=642455,222614,642314,222734 \
        outlet=outlets id=1,2 id_column=lfp_id outlet_id_column=outlet_id

</div>

![](r_accumulate_nc_lfp_example_multiple.png)

Calculate the longest flow paths for subwatersheds:

<div class="code">

    # set computational region
    g.region raster=elevation -p

    # calculate drainage directions using r.watershed
    r.watershed elevation=elevation drainage=drain_directions -s -a

    # get nsres
    eval `r.info -g map=elevation`

    # delineate streams using a threshold
    r.accumulate direction=drain_directions threshold=50000 stream=streams

    # populate stream lengths
    v.db.addtable map=streams
    v.to.db map=streams option=length columns=length

    # create points along the streams starting from downstream
    v.to.points -r input=streams output=stream_points dmax=$nsres

    # find outlets (downstream-most less nsres points)
    cats=`db.select -c sql="select stream_points_2.cat from stream_points_2 \
        inner join stream_points_1 on stream_points_1.cat = stream_points_2.lcat \
        where length-along > 0.5*$nsres and length-along < 1.5*$nsres"`
    cats=`echo $cats | tr " " ,`
    v.extract input=stream_points layer=2 cats=$cats output=stream_outlets

    # create the longest flow paths for all outlets
    r.accumulate direction=drain_directions lfp=lfp id_column=id \
        outlet=stream_outlets outlet_layer=2 outlet_id_column=lcat

    # delineate subwatersheds
    i=1
    coors=`v.report -c map=stream_outlets layer=2 option=coor | awk -F'|' '{printf "%s,%s\n", $4, $5}'`
    for coor in $coors; do
        r.water.outlet --o input=drain_directions output=tmp coordinates=$coor
        r.mapcalc expression="subwatershed_$i=if(isnull(tmp),0,1<<($i-1))"
        i=`expr $i + 1`
    done

    # patch subwatersheds
    subwatersheds=`g.list type=rast pattern=subwatershed_* sep=+`
    r.mapcalc express="subwatersheds=if($subwatersheds,$subwatersheds,null())"

    # convert subwatersheds to vector
    r.to.vect input=subwatersheds type=area output=subwatersheds

    # delete subwatershed rasters
    g.remove -f type=rast pattern=subwatershed*

</div>

![](r_accumulate_nc_lfp_example_subwatersheds.png)

## <span id="see-also">SEE ALSO</span>

*[r.accumulate](r.accumulate.html), [r.watershed](r.watershed.html), [r.stream.extract](r.stream.extract.html), [r.stream.distance](r.stream.distance.html)*  
[How to delineate stream networks in GRASS GIS](https://idea.isnew.info/how-to-delineate-stream-networks-in-grass-gis.html)  
[How to calculate the longest flow path in GRASS GIS](https://idea.isnew.info/how-to-calculate-the-longest-flow-path-in-grass-gis.html)

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com)

## SOURCE CODE

Available at: [r.accumulate.lessmem source code](https://github.com/OSGeo/grass-addons/tree/community/HuidaeCho/r.accumulate.lessmem) ([history](https://github.com/OSGeo/grass-addons/commits/community/HuidaeCho/r.accumulate.lessmem))

Latest change: Sunday May 31 16:33:43 2020 in commit: 220b157dfe9a7da500438187d52c5f01e3591575

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
