<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.mon2*** - Starts a graphics display monitor which can be controlled from the command line.

## KEYWORDS

[display](display.html), [CLI](topic_CLI.html)

## SYNOPSIS

<div id="name">

**d.mon2**  

</div>

**d.mon2 --help**  

<div id="synopsis">

**d.mon2** \[-**cbd**\] \[**width**=*integer*\] \[**height**=*integer*\] \[**handler**=*string*\] \[**tempfile**=*string*\] \[**percent**=*integer*\] \[**color**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Use the Cario driver to render images

**-b**  
output Bourne shell code to set up display

**-d**  
output DOS code to set up display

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

**width**=*integer*  
Width for display monitor if not set by GRASS_RENDER_WIDTH

Default: *800*

**height**=*integer*  
Height for display monitor if not set by GRASS_RENDER_HEIGHT

Default: *600*

**handler**=*string*  
Window program to use

Options: *ximgview, wximgview, wxpyimgview, qiv, none*

Default: *wximgview*

**tempfile**=*string*  
Name and location of temp file

**percent**=*integer*  
Percentage of CPU time to use

Default: *10*

**color**=*string*  
Background color, either a standard GRASS color or R:G:B triplet (separated by colons)

Default: *white*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This is just a little experiment to see if we can make the ximgview, wximgview, and wxpyimgview programs a bit simpler to start up.

Add this to your `~/.grass.bashrc` file:

<div class="code">

      if [ `echo "$GRASS_VERSION" | cut -f1 -d.` -eq 7 ] ; then
         alias d.mon='eval `d.mon.py -b`'
      fi

</div>

By default the temporary file will be stored in \$MAPSET/.tmp/ and cleared at the end of the session. You can put it somewhere else with the **tempfile** option. For example, when working remotely with PuTTY (ssh without tunnelled X) + Apache:

<div class="code">

       alias d.mon='eval `d.mon.py -b handler=none tempfile=/var/www/grassmap.png`'

</div>

then just hit reload in your web browser whenever a refresh is needed.

## <span id="author">AUTHOR</span>

Hamish Bowman  
Dunedin, New Zealand

## SOURCE CODE

Available at: [d.mon2 source code](https://github.com/OSGeo/grass-addons/tree/src/display/d.mon2) ([history](https://github.com/OSGeo/grass-addons/commits/src/display/d.mon2))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
