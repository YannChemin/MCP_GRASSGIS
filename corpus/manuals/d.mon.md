<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.mon*** - Controls graphics display monitors from the command line.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [monitors](keywords.html#monitors)

## SYNOPSIS

<div id="name">

**d.mon**  

</div>

**d.mon --help**  

<div id="synopsis">

**d.mon** \[-**lpcgsrtux**\] \[**start**=*string*\] \[**stop**=*string*\] \[**select**=*string*\] \[**width**=*value*\] \[**height**=*value*\] \[**resolution**=*value*\] \[**bgcolor**=*name*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List running monitors and exit

**-p**  
Print name of currently selected monitor and exit

**-c**  
Print commands for currently selected monitor and exit

**-g**  
Print path to support files of currently selected monitor and exit

**-s**  
Do not automatically select when starting

**-r**  
Release and stop currently selected monitor and exit

**-t**  
Disable true colors

**-u**  
Open output file in update mode

Requires --overwrite flag

**-x**  
Launch light-weight wx monitor without toolbars and statusbar

Requires 'start=wx0-7'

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

**start**=*string*  
Name of monitor to start

Options: *wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, png, ps, html, cairo*

**stop**=*string*  
Name of monitor to stop

Options: *wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, png, ps, html, cairo*

**select**=*string*  
Name of monitor to select

Options: *wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, png, ps, html, cairo*

**width**=*value*  
Width for display monitor if not set by GRASS_RENDER_WIDTH

Default value: 720

**height**=*value*  
Height for display monitor if not set by GRASS_RENDER_HEIGHT

Default value: 480

**resolution**=*value*  
Dimensions of display monitor versus current size

Example: resolution=2 enlarge display monitor twice to 1280x960

**bgcolor**=*name*  
Background color

Either a standard color name, R:G:B triplet, or "none"

Default: *white*

**output**=*name*  
Name for output file (when starting new monitor)

Ignored for 'wx' monitors

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#starting-a-monitor" class="toc">Starting a monitor</a>
  - <a href="#stopping-a-monitor" class="toc">Stopping a monitor</a>
  - <a href="#selecting-a-monitor" class="toc">Selecting a monitor</a>
  - <a href="#releasing-(unselecting)-a-monitor" class="toc">Releasing (unselecting) a monitor</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#wx0-monitor" class="toc">wx0 monitor</a>
  - <a href="#cairo-file-renderer-monitor" class="toc">CAIRO file renderer monitor</a>
  - <a href="#list-running-monitors" class="toc">List running monitors</a>
  - <a href="#show-currently-selected-monitor" class="toc">Show currently selected monitor</a>
  - <a href="#switching-between-monitors" class="toc">Switching between monitors</a>
  - <a href="#stopping-a-monitor" class="toc">Stopping a monitor</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.mon* allows the user to start, select, list, release, and stop available graphics monitors.

### <span id="starting-a-monitor">Starting a monitor</span>

In order to display on-screen GRASS graphics, the user must **start** and **select** a graphics monitor. By default, the **start** command actually runs two commands, to both start and select whatever monitor is named by the user. The user can get a list of running monitors by setting the **-l** flag on the command line. Note that some monitor [drivers](displaydrivers.html) use environment *[variables](variables.html)* or the specific *[driver documentation](variables.html#list-of-selected-grass-environment-variables-for-rendering)*.

When a monitor is *started*, it is therefore also (automatically) *selected* for output, unless the **-s** flag is set by the user; the user can also explicitly **select** a monitor that has been started.

The desired monitor should be started once and need not be restarted unless it is stopped for some reason. A monitor may continue to run for any length of time, even when no GRASS session is being run.

### <span id="stopping-a-monitor">Stopping a monitor</span>

A graphics monitor has two different types of status: monitor program *not running*, and monitor *running*. A monitor that has been started and/or selected will be listed as running; a monitor that has been stopped (or not started) will be listed as not running. The **-l** flag will list all currently running monitors.

### <span id="selecting-a-monitor">Selecting a monitor</span>

When the user *starts* a monitor, it is also (automatically) *selected* for graphics output unless the user sets the **-s** flag. In order to use (direct graphics output to) a monitor, the user must *select* that monitor for use, either by simply starting the monitor without the **-s** flag or by explicitly selecting the monitor for output. Only running monitors can be selected for graphics output.

The user can run multiple graphics monitors by simply starting each of the graphics monitors the user wishes to direct output to.

### <span id="releasing-(unselecting)-a-monitor">Releasing (unselecting) a monitor</span>

Currently *selected* a monitor can be released by **-r** flag.

## <span id="notes">NOTES</span>

*d.mon* is designed for interactive use. If non-interactive use is needed (e.g., in a script) set `GRASS_RENDER_IMMEDIATE=png` (or `=cairo`) and use the related environment [variables](variables.html) to control output size etc.

## <span id="examples">EXAMPLES</span>

### <span id="wx0-monitor">wx0 monitor</span>

To start the interactive *[wxGUI map display](wxGUI.html#map-display-window)*, run

<div class="code">

    d.mon start=wx0

</div>

<div style="margin: 10px" align="center">

<img src="d_mon_wx0.png" data-border="0" alt="Blank wx0 display" />  
*Figure: The initialization of display monitor wx0*

</div>

All subsequently displayed data will be rendered on monitor `wx0`.

<div class="code">

    g.region raster=elevation -p
    d.rast map=elevation

</div>

<div style="margin: 10px" align="center">

<img src="d_mon_wx0_raster.png" data-border="0" alt="Display wx0 with raster map" />  
*Figure: The display wx0 showing an elevation raster map*

</div>

### <span id="cairo-file-renderer-monitor">CAIRO file renderer monitor</span>

A CAIRO monitor can be started (and selected) by

<div class="code">

    d.mon start=cairo output=out.pdf

</div>

From this moment on all displayed data will be rendered into file `output.pdf`.

### <span id="list-running-monitors">List running monitors</span>

To list the currently running monitors, use

<div class="code">

    d.mon -l

    List of running monitors:
    wx0
    cairo

</div>

### <span id="show-currently-selected-monitor">Show currently selected monitor</span>

To identify the currently selected monitor, use

<div class="code">

    d.mon -p

    cairo

</div>

### <span id="switching-between-monitors">Switching between monitors</span>

To switch back to interactive display mode, here to an earlier started and still running wxGUI monitor, use

<div class="code">

    d.mon select=wx0

</div>

### <span id="stopping-a-monitor">Stopping a monitor</span>

To close the wxGUI monitor, run

<div class="code">

    d.mon stop=wx0

</div>

## <span id="see-also">SEE ALSO</span>

*[d.erase](d.erase.html), [d.redraw](d.redraw.html), [d.rast](d.rast.html), [d.vect](d.vect.html), [d.frame](d.frame.html)*

See also [list of variables for rendering](variables.html#list-of-selected-grass-environment-variables-for-rendering), [display drivers](displaydrivers.html)

## <span id="author">AUTHOR</span>

Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [d.mon source code](https://github.com/OSGeo/grass/tree/main/display/d.mon) ([history](https://github.com/OSGeo/grass/commits/main/display/d.mon))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
