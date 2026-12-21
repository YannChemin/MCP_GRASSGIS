<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.title*** - Create a TITLE for a raster map in a form suitable for display with d.text.

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html)

## SYNOPSIS

<div id="name">

**d.title**  

</div>

**d.title --help**  

<div id="synopsis">

**d.title** \[-**dfs**\] **map**=*name* \[**color**=*string*\] \[**size**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Draw title on current display

**-f**  
Do a fancier title

**-s**  
Do a simple title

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
Name of raster map

**color**=*string*  
Sets the text color

Default: *black*

**size**=*float*  
Sets the text size as percentage of the frame's height

Options: *0-100*

Default: *4.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.title* generates to standard output a string which can be used by *[d.text](d.text.html)* to draw a TITLE for the raster map layer *name* in the active display frame on the graphics monitor. Output created by *d.title* can be redirected into a file, or piped directly into *[d.text](d.text.html)* to display the map TITLE created by *d.title*. The map TITLE created will include the map layer's name, TITLE, MAPSET, LOCATION_NAME, geographic region boundary coordinates, and cell resolution. If the **-d** draw flag is used, then *d.title* will call *d.text* for you and the title will be automatically rendered to the display.

## <span id="notes">NOTES</span>

The text created with *[d.text](d.text.html)* will not necessarily fit within the active display frame on the graphics monitor; the user should choose a text size appropriate to this frame.

## <span id="examples">EXAMPLES</span>

For example, a user wishing to create a suitable TITLE for the Spearfish, SD *soils* map layer and to display this TITLE in the active display frame on the graphics monitor might type the following:

<div class="code">

    d.title map=soils color=red size=5 > TITLE.file
    d.text < TITLE.file

</div>

Alternately, the user might pipe *d.title* output directly into *[d.text](d.text.html):*

<div class="code">

    d.title map=soils color=red size=5 | d.text

</div>

A file created by *d.title* can be displayed with *[d.text](d.text.html)*. Information contained in this file takes precedence over the *color* and *size* parameters for *[d.text](d.text.html)*.

## <span id="see-also">SEE ALSO</span>

*[d.font](d.font.html), [d.text](d.text.html)*

## <span id="author">AUTHOR</span>

James Westervelt, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.title source code](https://github.com/OSGeo/grass/tree/main/display/d.title) ([history](https://github.com/OSGeo/grass/commits/main/display/d.title))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
