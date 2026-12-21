<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## Display drivers

<div class="toc">

#### Table of contents

- <a href="#notes" class="toc">NOTES</a>
  - <a href="#grass_render_command" class="toc">GRASS_RENDER_COMMAND</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

The current command line rendering mechanism is direct rendering into a file. The driver is selected by setting the `GRASS_RENDER_IMMEDIATE` variable or by running *[d.mon](d.mon.html)* module.

**List of available display drivers:**

- [Cairo driver](cairodriver.html)
- [PNG driver](pngdriver.html)
- [PS driver (Postscript)](psdriver.html)
- [HTMLMAP driver](htmldriver.html)

## <span id="notes">NOTES</span>

### <span id="grass_render_command">GRASS_RENDER_COMMAND</span>

If environmental variable GRASS_RENDER_COMMAND is defined, rendering is redirected by display library to the given external command defined by this variable. Currently only Python scripts are supported.

Lets start with simple example of Python script called *render.py*:

<div class="code">

    #!/usr/bin/env python3

    import os
    import sys

    import grass.script as gs
    from grass.script import task as gtask

    os.environ['GRASS_RENDER_IMMEDIATE'] = 'default'
    os.environ['GRASS_RENDER_FILE'] = 'output.png'

    cmd, dcmd = gtask.cmdstring_to_tuple(sys.argv[1])

    gs.run_command('d.text', text="Test of GRASS_RENDER_COMMAND redirection")

    os.environ['GRASS_RENDER_FILE_READ'] = 'TRUE'
    gs.run_command(cmd, **dcmd)

</div>

After defining GRASS_RENDER_COMMAND variable (example for Bash):

<div class="code">

    export GRASS_RENDER_COMMAND=render.py

</div>

Display GRASS modules like *[d.rast](d.rast.html)* or *[d.vect](d.vect.html)* will be executed by *render.py* program. For example the command

<div class="code">

    d.vect roadsmajor

</div>

produces output PNG file *output.png* which will contain rendered features from vector map *roadsmajor* and sample text *"Test of GRASS_RENDER_COMMAND redirection"*.

## <span id="see-also">SEE ALSO</span>

*[d.mon](d.mon.html), [variables](variables.html#list-of-selected-grass-environment-variables-for-rendering)*

## SOURCE CODE

Available at: [Display drivers source code](https://github.com/OSGeo/grass/tree/main/display) ([history](https://github.com/OSGeo/grass/commits/main/display))

Latest change: Wednesday Dec 02 09:24:47 2026 in commit: 39d53001a4f5952811d39fdfcecd5923395903c9

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
