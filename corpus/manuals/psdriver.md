<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## PostScript DISPLAY DRIVER

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#usage" class="toc">USAGE</a>
  - <a href="#environment-variables" class="toc">Environment variables</a>
  - <a href="#example" class="toc">Example</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

*PS display driver* to create PostScript files.

## <span id="description">DESCRIPTION</span>

The PS driver generates a PostScript file from GRASS display commands.

## <span id="usage">USAGE</span>

### <span id="environment-variables">Environment variables</span>

The PS driver can be enabled by setting **GRASS_RENDER_IMMEDIATE** variable, eg.

<div class="code">

    export GRASS_RENDER_IMMEDIATE=ps

</div>

Several environment variables affect the operation of the PS driver:

- **GRASS_RENDER_WIDTH=xxx**  
  the width of the image map (default is 640).
- **GRASS_RENDER_HEIGHT=yyy**  
  the height of the image map (default is 480).
- **GRASS_RENDER_TRUECOLOR=\[TRUE\|FALSE\]**  
  sets true-color support. Default is FALSE.
- **GRASS_RENDER_FILE**  
  name of output file. If it ends with ".eps" an EPS file will be created.
- **GRASS_RENDER_PS_PAPER**  
  sets the screen dimensions and margins to fit a standard paper size, see also GRASS_RENDER_WIDTH, GRASS_RENDER_HEIGHT.
- **GRASS_RENDER_PS_LANDSCAPE**  
  if `TRUE`, the screen is rotated 90 degrees counter-clockwise so that a "landscape" screen fits better on "portrait" paper.
- **GRASS_RENDER_PS_HEADER**  
  if `FALSE`, the output is appended to any existing file, and no prolog or setup sections are generated.
- **GRASS_RENDER_PS_TRAILER**  
  if `FALSE`, no trailer section is generated.

### <span id="example">Example</span>

<div class="code">

    export GRASS_RENDER_IMMEDIATE=ps
    export GRASS_RENDER_TRUECOLOR=TRUE

    g.region raster=elevation
    d.rast elevation
    d.vect roadsmajor color=red

</div>

This writes a file named `map.ps` in your current directory.

## <span id="notes">NOTES</span>

The resolution of the output files is defined by current region extents. Use `g.region -p` to get the number of rows and cols and use the environment variables to set the image size. If you would like a larger image, multiply both rows and cols by the same whole number to preserve the aspect ratio.

GRASS_RENDER_TRUECOLOR requires either PostScript level 2 or level 1 plus the colorimage and setrgbcolor operators (this is the case for colour printers which pre-date level 2 PostScript).

Masked images (`d.rast`, `d.rgb`, `d.his -n`) require PostScript level 3.

## <span id="see-also">SEE ALSO</span>

*[Cairo driver](cairodriver.html), [PNG driver](pngdriver.html), [HTML driver](htmldriver.html), [variables](variables.html)*  
  
*[d.rast](d.rast.html), [d.vect](d.vect.html), [d.mon](d.mon.html), [d.erase](d.erase.html), [d.redraw](d.redraw.html)*

## <span id="author">AUTHOR</span>

Glynn Clements, 2007

## SOURCE CODE

Available at: [PostScript DISPLAY DRIVER source code](https://github.com/OSGeo/grass/tree/main/lib/psdriver) ([history](https://github.com/OSGeo/grass/commits/main/lib/psdriver))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
