<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.lrs.where*** - Finds line id and real km+offset for given points in vector map using linear reference system.

## KEYWORDS

[vector](vector.html), [linear reference system](topic_linear_reference_system.html), [network](keywords.html#network)

## SYNOPSIS

<div id="name">

**v.lrs.where**  

</div>

**v.lrs.where --help**  

<div id="synopsis">

**v.lrs.where** **lines**=*name* **points**=*name* \[**llayer**=*string*\] \[**player**=*string*\] \[**rsdriver**=*string*\] \[**rsdatabase**=*string*\] **rstable**=*string* \[**threshold**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**lines**=*name* **\[required\]**  
Name of input vector map

Input vector map containing lines

**points**=*name* **\[required\]**  
Name of input vector map

Input vector map containing points

**llayer**=*string*  
Layer number or name

Line layer

Default: *1*

**player**=*string*  
Layer number or name

Point layer

Default: *1*

**rsdriver**=*string*  
Driver name for reference system table

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**rsdatabase**=*string*  
Database name for reference system table

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**rstable**=*string* **\[required\]**  
Name of the reference system table

**threshold**=*float*  
Maximum distance to nearest line

Default: *1000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.lrs.where* identifies line id and real milepost+offset for points in vector map using linear reference system.

## <span id="example">EXAMPLE</span>

This example is written for the Spearfish dataset (it continues the example from *v.lrs.create*).

In this example, the 'route_lrs' shall be queried for unknown positions (points, stored in the map *newpoints*) along the LRS:

<div class="code">

    # generate query points
    echo "590866.15|4926737.0
    590933|4927133" | v.in.ascii out=newpoints

    v.lrs.where lines=route_lrs points=newpoints rstable=route_lrs
    pcat|lid|mpost|offset
    pcat|lid|mpost|offset
    1|22|4.000000+212.091461
    2|22|6.000000+188.112093

    # verification
    g.region vector=route_lrs n=n+100 s=s-100 -p
    d.erase
    d.vect route_lrs
    d.vect busstops disp=attr attr=cat size=10 bg=white lcol=blue yref=bottom
    d.vect busstops icon=basic/circle fcol=blue
    d.vect newpoints col=red

    # measure distance to previous bus stop:
    # use measuring tool in graphical user interface

</div>

## <span id="see-also">SEE ALSO</span>

*[v.lrs.where](v.lrs.create.html), [v.lrs.segment](v.lrs.segment.html), [v.lrs.label](v.lrs.label.html)*

*[LRS tutorial](lrs.html),  
[Introducing the Linear Reference System in GRASS](https://foss4g.asia/2004/Full%20Paper_PDF/Introducing%20the%20Linear%20Reference%20System%20in%20GRASS.pdf)*

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-irst/MPA Solutions  
Documentation update (based on above journal article and available fragments): Markus Neteler

## SOURCE CODE

Available at: [v.lrs.where source code](https://github.com/OSGeo/grass/tree/main/vector/v.lrs/v.lrs.where) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.lrs/v.lrs.where))

Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
