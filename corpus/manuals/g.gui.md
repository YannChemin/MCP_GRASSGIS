<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui*** - Launches a GRASS graphical user interface (GUI) session.  
Optionally updates default user interface settings.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [user interface](keywords.html#user%20interface)

## SYNOPSIS

<div id="name">

**g.gui**  

</div>

**g.gui --help**  

<div id="synopsis">

**g.gui** \[-**fdn**\] \[**ui**=*string*\] \[**workspace**=*name.gxw*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Start GUI in the foreground

By default the GUI starts in the background and control is immediately returned to the caller. When GUI runs in foregreound, it blocks the command line

**-d**  
Update default user interface settings

**-n**  
Do not launch GUI after updating the default user interface settings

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

**ui**=*string*  
User interface

Options: *wxpython, text, gtext*

Default: *wxpython*

**wxpython**: wxPython based GUI (wxGUI)

**text**: command line interface only

**gtext**: command line interface with GUI startup screen

**workspace**=*name.gxw*  
Name of workspace file to load on start-up

This is valid only for wxGUI (wxpython)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#set-default-user-interface-settings" class="toc">Set default user interface settings</a>
  - <a href="#load-workspace-from-command-line" class="toc">Load workspace from command line</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *g.gui* module allows user to start the Graphical User Interface (GUI) from the command line prompt or to change the default User Interface (UI) settings.

GRASS comes with both a wxPython-based GUI aka *[wxGUI](wxGUI.html)* (**ui=wxpython**) and command line text-based UI (**ui=text**).

## <span id="notes">NOTES</span>

If the **-d** update flag is given or the `GRASS_GUI` environmental [variable](variables.html) is unset, then the GRASS internal variable `GUI` is permanently changed and the selected **ui** will be used as the default UI from then on.

All GRASS internal variables (see *[g.gisenv](g.gisenv.html)*) are stored in the user's home directory in a hidden file called `$HOME/.grass8/rc` on Unix-based operating systems and `%APPDATA%\GRASS8\rc` on MS Windows. Note that these GRASS internal variables are not the shell environment variables and the `rc` file is not a classic UNIX run command file, it just contains persistent GRASS variables.

## <span id="examples">EXAMPLES</span>

### <span id="set-default-user-interface-settings">Set default user interface settings</span>

Set default user interface setting to command line, text-based UI:

<div class="code">

    g.gui -d ui=text

</div>

Set default user interface setting to the graphical user interface (GUI) and *launch* the GUI:

<div class="code">

    g.gui -d ui=wxpython

</div>

Set default user interface setting to the graphical user interface (GUI) but *do not launch* the GUI:

<div class="code">

    g.gui -dn ui=wxpython

</div>

### <span id="load-workspace-from-command-line">Load workspace from command line</span>

Start the GUI from command line with an existing workspace:

<div class="code">

    g.gui workspace=myproject.gxw

</div>

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [g.gisenv](g.gisenv.html), [GRASS variables](variables.html)*

[wxGUI wiki page](https://grasswiki.osgeo.org/wiki/WxPython-based_GUI_for_GRASS)

## <span id="authors">AUTHORS</span>

Martin Landa, FBK-irst, Trento, Italy  
Hamish Bowman, Otago University, Dunedin, New Zealand (fine tuning)

## SOURCE CODE

Available at: [g.gui source code](https://github.com/OSGeo/grass/tree/main/general/g.gui) ([history](https://github.com/OSGeo/grass/commits/main/general/g.gui))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
