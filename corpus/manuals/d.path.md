<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.path*** - Finds shortest path for selected starting and ending node.

## KEYWORDS

[display](display.html), [network](topic_network.html), [shortest path](keywords.html#shortest%20path)

## SYNOPSIS

<div id="name">

**d.path**  

</div>

**d.path --help**  

<div id="synopsis">

**d.path** \[-**gb**\] **map**=*name* \[**arc_type**=*string*\[,*string*,...\]\] **coordinates**=*x1,y1,x2,y2* \[**arc_layer**=*string*\] \[**node_layer**=*string*\] \[**arc_column**=*string*\] \[**arc_backward_column**=*string*\] \[**node_column**=*string*\] \[**highlight_color**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Use geodesic calculation for longitude-latitude locations

**-b**  
Render bold lines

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

**arc_type**=*string\[,*string*,...\]*  
Arc type

Options: *line, boundary*

Default: *line,boundary*

**coordinates**=*x1,y1,x2,y2* **\[required\]**  
Starting and ending coordinates

**arc_layer**=*string*  
Arc layer

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**node_layer**=*string*  
Node layer

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *2*

**arc_column**=*string*  
Arc forward/both direction(s) cost column (number)

**arc_backward_column**=*string*  
Arc backward direction cost column (number)

**node_column**=*string*  
Node cost column

**highlight_color**=*string*  
Highlight color

Default: *red*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.path* enables shortest path vector networking. Costs may be either line lengths, or attributes saved in a database table. Supported are cost assignments for both arcs and nodes, and also different in both directions of a vector line. For areas cost will be calculated along boundary lines.

## <span id="note">NOTE</span>

The user needs to display a vector map before using d.path. If no graphics monitor is open, a file `map.png` is generated in the current directory.

The 'from' and 'to' points are entered by mouse into the map displayed in the GRASS monitor, or if the **coordinates** option is used they can be specified non-interactively. The actions bound to the mouse buttons are described in the terminal window when running the command.

To calculate shortest path non-interactively and save the path to a new vector map, use the *v.net.path* module.

## <span id="examples">EXAMPLES</span>

Interactive shortest path routing on road network (North Carolina sample dataset):

<div class="code">

    g.region vector=roadsmajor -p
    d.vect roadsmajor
    d.path roadsmajor coordinates=668646.15,224447.16,668348.83,235894.02

</div>

Non-interactive shortest path routing on road network (North Carolina sample dataset):

<div class="code">

    d.path -b roadsmajor coordinates=668646.15,224447.16,668348.83,235894.02

</div>

## <span id="see-also">SEE ALSO</span>

*[v.net.path](v.net.path.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [d.path source code](https://github.com/OSGeo/grass/tree/main/display/d.path) ([history](https://github.com/OSGeo/grass/commits/main/display/d.path))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
