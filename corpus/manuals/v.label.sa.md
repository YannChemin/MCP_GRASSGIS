<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.label.sa*** - Create optimally placed labels for vector map(s)

## KEYWORDS

[vector](vector.html), [paint labels](topic_paint_labels.html)

## SYNOPSIS

<div id="name">

**v.label.sa**  

</div>

**v.label.sa --help**  

<div id="synopsis">

**v.label.sa** **map**=*name* \[**type**=*string*\[,*string*,...\]\] \[**layer**=*string*\] **column**=*string* **labels**=*name* **font**=*string* \[**size**=*float*\] \[**isize**=*float*\] \[**charset**=*string*\] \[**color**=*string*\] \[**hcolor**=*string*\] \[**hwidth**=*float*\] \[**background**=*string*\] \[**opaque**=*yes\|no*\] \[**border**=*string*\] \[**width**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, area*

Default: *point,line,area*

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*string* **\[required\]**  
Name of attribute column to be used for labels

**labels**=*name* **\[required\]**  
Name for new paint-label file

**font**=*string* **\[required\]**  
Name of TrueType font (as listed in the fontcap)

**size**=*float*  
Label size (in map-units)

Default: *100*

**isize**=*float*  
Icon size of point features (in map-units)

Default: *10*

**charset**=*string*  
Character encoding (default: UTF-8)

Default: *UTF-8*

**color**=*string*  
Text color

Options: *aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow*

Default: *black*

**hcolor**=*string*  
Highlight color for text

Options: *none, aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow*

Default: *none*

**hwidth**=*float*  
Width of highlight coloring

Default: *0*

**background**=*string*  
Background color

Options: *none, aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow*

Default: *none*

**opaque**=*yes\|no*  
Opaque to vector (only relevant if background color is selected)

Options: *yes, no*

Default: *yes*

**border**=*string*  
Border color

Options: *none, aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow*

Default: *none*

**width**=*float*  
Border width (only for ps.map output)

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.label.sa* makes a label-file from a GRASS vector map with labels created from attributes in the attached table. The labels are placed in as optimal place as possible. The label file has the same syntax as the one created by [v.label](https://grass.osgeo.org/grass-stable/manuals/v.label.html)

## <span id="example">EXAMPLE</span>

North Carolina example:

<div class="code">

    # get font names:
    d.font -L

    v.label.sa roadsmajor labels=roads_labels column=ROAD_NAME color=red \
               background=white size=250 font=Vera

    # set region:
    g.region raster=lsat7_2002_10 -p

    # display:
    d.rgb b=lsat7_2002_10 g=lsat7_2002_20 r=lsat7_2002_30
    d.vect roadsmajor col=yellow
    d.labels roads_labels

</div>

![Road labeling with v.label.sa](v_label_sa.jpg)  
*Road labeling with v.label.sa (Raleigh, North Carolina, USA, area)*

## <span id="references">REFERENCES</span>

Edmondson, Christensen, Marks and Shieber: A General Cartographic Labeling Algorithm, Cartographica, Vol. 33, No. 4, Winter 1996, pp. 13-23 The algorithm works by the principle of Simulated Annealing.

## <span id="see-also">SEE ALSO</span>

*[d.labels](https://grass.osgeo.org/grass-stable/manuals/d.labels.html), [v.label](https://grass.osgeo.org/grass-stable/manuals/v.label.html), [ps.map](https://grass.osgeo.org/grass-stable/manuals/ps.map.html)  
[Wikipedia article on simulated annealing](https://en.wikipedia.org/wiki/Simulated_Annealing)*  

## <span id="author">AUTHOR</span>

Wolf Bergenheim

## SOURCE CODE

Available at: [v.label.sa source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.label.sa) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.label.sa))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
