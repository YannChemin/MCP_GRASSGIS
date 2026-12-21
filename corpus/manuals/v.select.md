<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.select*** - Selects features from vector map (A) by features from other vector map (B).

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [spatial query](keywords.html#spatial%20query)

## SYNOPSIS

<div id="name">

**v.select**  

</div>

**v.select --help**  

<div id="synopsis">

**v.select** \[-**tcr**\] **ainput**=*name* \[**alayer**=*string*\] \[**atype**=*string*\[,*string*,...\]\] **binput**=*name* \[**blayer**=*string*\] \[**btype**=*string*\[,*string*,...\]\] **output**=*name* **operator**=*string* \[**relate**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Do not create attribute table

**-c**  
Do not skip features without category

**-r**  
Reverse selection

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

**ainput**=*name* **\[required\]**  
Name of input vector map

Input vector map from which to select features (A)

**alayer**=*string*  
Layer number (vector map A)

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**atype**=*string\[,*string*,...\]*  
Feature type (vector map A)

Input feature type

Options: *point, line, boundary, centroid, area*

Default: *point,line,area*

**binput**=*name* **\[required\]**  
Name of input vector map

Query vector map (B)

**blayer**=*string*  
Layer number (vector map B)

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**btype**=*string\[,*string*,...\]*  
Feature type (vector map B)

Input feature type

Options: *point, line, boundary, centroid, area*

Default: *point,line,area*

**output**=*name* **\[required\]**  
Name for output vector map

**operator**=*string* **\[required\]**  
Operator defines required relation between features

A feature is written to output if the result of operation 'ainput operator binput' is true. An input feature is considered to be true, if category of given layer is defined.

Options: *overlap, equals, disjoint, intersects, touches, crosses, within, contains, overlaps, relate*

Default: *overlap*

**overlap**: features partially or completely overlap

**equals**: features are spatially equals (using GEOS)

**disjoint**: features do not spatially intersect (using GEOS)

**intersects**: features spatially intersect (using GEOS)

**touches**: features spatially touches (using GEOS)

**crosses**: features spatially crosses (using GEOS)

**within**: feature A is completely inside feature B (using GEOS)

**contains**: feature B is completely inside feature A (using GEOS)

**overlaps**: features spatially overlap (using GEOS)

**relate**: feature A is spatially related to feature B (using GEOS, requires 'relate' option)

**relate**=*string*  
Intersection Matrix Pattern used for 'relate' operator

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#overlap:-features-partially-or-completely-overlap-(using-grass)" class="toc">OVERLAP: features partially or completely overlap (using GRASS)</a>
  - <a href="#overlaps-features-spatially-overlap-(using-geos)" class="toc">OVERLAPS features spatially overlap (using GEOS)</a>
  - <a href="#disjoint:-features-do-not-spatially-intersect-(using-geos)" class="toc">DISJOINT: features do not spatially intersect (using GEOS)</a>
  - <a href="#equals:-features-are-spatially-equals-(using-geos)" class="toc">EQUALS: features are spatially equals (using GEOS)</a>
  - <a href="#intersects:-features-spatially-intersect-(using-geos)" class="toc">INTERSECTS: features spatially intersect (using GEOS)</a>
  - <a href="#touches:-features-spatially-touches-(using-geos)" class="toc">TOUCHES: features spatially touches (using GEOS)</a>
  - <a href="#crosses:-features-spatially-crosses-(using-geos)" class="toc">CROSSES: features spatially crosses (using GEOS)</a>
  - <a href="#within-feature-a-is-completely-inside-feature-b-(using-geos)" class="toc">WITHIN feature A is completely inside feature B (using GEOS)</a>
  - <a href="#contains-feature-b-is-completely-inside-feature-a-(using-geos)" class="toc">CONTAINS feature B is completely inside feature A (using GEOS)</a>
  - <a href="#relate-feature-a-is-spatially-related-to-feature-b-(using-geos)" class="toc">RELATE feature A is spatially related to feature B (using GEOS)</a>
  - <a href="#extraction-of-points-falling-into-a-polygon" class="toc">Extraction of points falling into a polygon</a>
  - <a href="#extraction-of-lines-overlapping-with-a-polygon" class="toc">Extraction of lines overlapping with a polygon</a>
  - <a href="#extraction-of-areas-overlapping-with-a-line" class="toc">Extraction of areas overlapping with a line</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.select* allows the user to select features from a vector map by features from another one.

Supported operators (without GEOS; using GRASS' own algorithm):

- **overlap** - features partially or completely overlap (GEOS equivalent: intersects)

Supported operators (internally using [GEOS](https://trac.osgeo.org/geos/) - Geometry Engine, Open Source):

- **equals** - features are spatially equals
- **disjoint** - features do not spatially intersect
- **intersects** - features spatially intersect (equivalent to native 'overlap')
- **touches** - features spatially touches
- **crosses** - features spatially crosses
- **within** - feature A is completely inside feature B
- **contains** - feature B is completely inside feature A
- **overlaps** - features spatially overlap
- **relate** - feature A is spatially related to feature B

## <span id="notes">NOTES</span>

Only features with category numbers will be considered. If required the *[v.category](v.category.html)* module can be used to add them. Typically boundaries do not need to be given a category number, as an area's attributes are inherited from the centroid. Typically points, lines, and centroids will always want to have a cat number. E.g. take a road which separates two farms. It is ambiguous as to which farm an attribute that is attached to the road belongs to. The boundary only needs a cat number if it will hold its own attributes, such as road name or pavement form. A centroid in each paddock holds the information with respect to ownership, area, etc.

## <span id="examples">EXAMPLES</span>

Preparation of example data (North Carolina sample dataset):

<div class="code">

    # Create an grid for overlaying to ZIP code vector map
    v.mkgrid map=boxgrid grid=10,10 position=coor \
             coordinates=583600,201500 box=5000,5000

    # set region to ZIP codes and boxgrid vector maps
    g.region vector=zipcodes_wake,boxgrid -p res=100 -a
    # enlarge region a bit for "white border" around map in monitor
    g.region n=n+1000 s=s-1000 w=w-1000 e=e+1000 -p
    d.mon wx0

</div>

### <span id="overlap:-features-partially-or-completely-overlap-(using-grass)">OVERLAP: features partially or completely overlap (using GRASS)</span>

Select grid boxes (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=boxgrid fill_color=85:130:176
    v.select ainput=boxgrid binput=zipcodes_wake output=v_select_OVERLAP operator=overlap
    d.vect map=v_select_OVERLAP
    d.vect map=zipcodes_wake type=boundary color=255:255:50

</div>

![v.select with OVERLAP operator](v_select_op_overlap.png)  
v.select with OVERLAP operator: selected grid boxes shown in yellow (using GRASS method)

### <span id="overlaps-features-spatially-overlap-(using-geos)">OVERLAPS features spatially overlap (using GEOS)</span>

Select grid boxes (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=boxgrid fill_color=85:130:176
    v.select ainput=boxgrid binput=zipcodes_wake output=v_select_OVERLAPS operator=overlaps
    d.vect map=v_select_OVERLAPS
    d.vect map=zipcodes_wake type=boundary color=255:255:50

</div>

![v.select with OVERLAPS operator](v_select_op_overlaps.png)  
v.select with OVERLAPS operator: selected grid boxes shown in yellow (using GEOS method)

### <span id="disjoint:-features-do-not-spatially-intersect-(using-geos)">DISJOINT: features do not spatially intersect (using GEOS)</span>

Select grid boxes (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=boxgrid fill_color=85:130:176
    v.select ainput=boxgrid binput=zipcodes_wake output=v_select_DISJOINT operator=disjoint
    d.vect map=v_select_DISJOINT
    d.vect map=zipcodes_wake type=boundary color=255:255:50

</div>

![v.select with DISJOINT operator](v_select_op_disjoint.png)  
v.select with DISJOINT operator: selected grid boxes shown in yellow

### <span id="equals:-features-are-spatially-equals-(using-geos)">EQUALS: features are spatially equals (using GEOS)</span>

Select zipcode polygon (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    v.extract input=zipcodes_wake where=ZIPCODE_ID=35 output=zipcodeID35
    v.select ainput=zipcodes_wake binput=zipcodeID35 output=v_select_EQUALS operator=equals
    d.vect map=v_select_EQUALS
    d.vect map=zipcodes_wake type=boundary color=255:255:50

</div>

![v.select with EQUALS operator](v_select_op_equals.png)  
v.select with EQUALS operator: selected grid boxes shown in yellow

### <span id="intersects:-features-spatially-intersect-(using-geos)">INTERSECTS: features spatially intersect (using GEOS)</span>

Select zipcode polygons (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=boxgrid fill_color=85:130:176
    v.select ainput=zipcodes_wake binput=boxgrid output=v_select_INTERSECTS operator=intersects
    d.vect map=v_select_INTERSECTS
    d.vect map=boxgrid type=boundary color=255:255:50

</div>

![v.select with INTERSECTS operator](v_select_op_intersects.png)  
v.select with INTERSECTS operator: selected grid boxes shown in yellow

### <span id="touches:-features-spatially-touches-(using-geos)">TOUCHES: features spatially touches (using GEOS)</span>

Select polygons (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=zipcodeID35 fill_color=85:130:176
    v.select ainput=zipcodes_wake binput=zipcodeID35 output=v_select_TOUCHES operator=touches
    d.vect map=v_select_TOUCHES
    d.vect map=zipcodes_wake type=boundary color=255:255:50

</div>

![v.select with TOUCHES operator](v_select_op_touches.png)  
v.select with TOUCHES operator: selected polygons shown in yellow (blue: input polygon)

### <span id="crosses:-features-spatially-crosses-(using-geos)">CROSSES: features spatially crosses (using GEOS)</span>

Select zipcode polygons by lines (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=busroute1 color=200:27:27 width=3
    v.select ainput=zipcodes_wake binput=busroute1 output=v_select_CROSSES operator=crosses
    d.vect map=v_select_CROSSES
    d.vect map=zipcodes_wake type=boundary color=255:255:50
    d.vect map=busroute1 color=200:27:27 width=3

</div>

![v.select with CROSSES operator](v_select_op_crosses.png)  
v.select with CROSSES operator: selected polygons shown in yellow (red: input lines)

### <span id="within-feature-a-is-completely-inside-feature-b-(using-geos)">WITHIN feature A is completely inside feature B (using GEOS)</span>

Select zipcode polygons (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=boundary_county fill_color=85:130:176
    v.select ainput=zipcodes_wake binput=boundary_county output=v_select_WITHIN operator=within
    d.vect map=v_select_WITHIN

</div>

![v.select with WITHIN operator](v_select_op_within.png)  
v.select with WITHIN operator: selected polygons shown in yellow (blue: input polygons)

### <span id="contains-feature-b-is-completely-inside-feature-a-(using-geos)">CONTAINS feature B is completely inside feature A (using GEOS)</span>

Select zipcode polygon (North Carolina sample dataset):

#### CONTAINS with polygons

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=zipcodeID35 fill_color=85:130:176
    v.select ainput=zipcodes_wake binput=zipcodeID35 \
             output=v_select_CONTAINS_pol operator=contains
    d.vect map=v_select_CONTAINS

</div>

![v.select with CONTAINS operator](v_select_op_contains_pol.png)  
v.select with CONTAINS operator: selected polygon shown in yellow (blue: input polygon, not visible)

#### CONTAINS with points

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=hospitals fill_color=195:31:31 icon=basic/cross3 size=10
    v.select ainput=zipcodes_wake binput=hospitals \
             output=v_select_CONTAINS_pnts operator=contains
    d.vect map=v_select_CONTAINS_pnts
    d.vect map=hospitals fill_color=195:31:31 icon=basic/cross3 size=10

</div>

![v.select with CONTAINS operator](v_select_op_contains_pnts.png)  
v.select with CONTAINS operator: selected polygons shown in yellow (red: input points)

### <span id="relate-feature-a-is-spatially-related-to-feature-b-(using-geos)">RELATE feature A is spatially related to feature B (using GEOS)</span>

This operator additionally requires the **relate** parameter (in other GIS called 'ST_Relate'). This operator allows calculating the [Dimensionally Extended nine-Intersection Model (DE-9IM)](https://en.wikipedia.org/wiki/DE-9IM). In the following one example: Select polygon with 'TOUCHES' operator (North Carolina sample dataset):

<div class="code">

    d.vect map=zipcodes_wake fill_color=0:128:0
    d.vect map=zipcodeID35 fill_color=85:130:176
    v.select ainput=zipcodeID35 binput=zipcodes_wake \
             output=v_select_TOUCHES_relate operator=relate relate='T********'
    d.vect map=v_select_TOUCHES

</div>

The result of `relate='T********'` is the same as seen above in the example 'TOUCHES'. See the [DE-9IM](https://en.wikipedia.org/wiki/DE-9IM) page for related operators and their definition.

### <span id="extraction-of-points-falling-into-a-polygon">Extraction of points falling into a polygon</span>

Extract fire stations (points) falling into urban area (polygon) - North Carolina data set (point in polygon test):

<div class="code">

    v.select ainput=firestations binput=urbanarea output=urban_firestations \
             operator=overlap

</div>

### <span id="extraction-of-lines-overlapping-with-a-polygon">Extraction of lines overlapping with a polygon</span>

Extract railroad lines from zip code map overlapping with the urban area (line in polygon test):

<div class="code">

    v.select ainput=railroads binput=urbanarea \
             output=railroads_in_urbanarea operator=overlap

</div>

### <span id="extraction-of-areas-overlapping-with-a-line">Extraction of areas overlapping with a line</span>

Extract those areas from zip code map which overlap with railroads (polygon on line test):

<div class="code">

    # first add a tiny buffer around railroad lines:
    v.buffer input=railroads output=railroads_buf20m \
      distance=20

    v.select ainput=zipcodes_wake binput=railroads_buf20m \
      output=zipcodes_wake_railroads operator=overlap

</div>

## <span id="see-also">SEE ALSO</span>

*[v.category](v.category.html), [v.clip](v.clip.html), [v.overlay](v.overlay.html), [v.extract](v.extract.html)*

[GRASS SQL interface](sql.html)  
[GEOS](https://trac.osgeo.org/geos/) - Geometry Engine, Open Source

## <span id="authors">AUTHORS</span>

Radim Blazek  
GEOS support by Martin Landa, Czech Technical University in Prague, Czech Republic  
ZIP code examples by Carol X. Garzon-Lopez, Trento, Italy

## SOURCE CODE

Available at: [v.select source code](https://github.com/OSGeo/grass/tree/main/vector/v.select) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.select))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
