<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.tileset*** - Produces tilings of the source projection for use in the destination region and projection.

## KEYWORDS

[raster](raster.html), [tiling](topic_tiling.html)

## SYNOPSIS

<div id="name">

**r.tileset**  

</div>

**r.tileset --help**  

<div id="synopsis">

**r.tileset** \[-**gw**\] \[**region**=*string*\] **sourceproj**=*string* \[**sourcescale**=*string*\] \[**destproj**=*string*\] \[**destscale**=*string*\] \[**maxcols**=*integer*\] \[**maxrows**=*integer*\] \[**overlap**=*integer*\] \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Produces shell script output

**-w**  
Produces web map server query string output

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

**region**=*string*  
Name of region to use instead of current region for bounds and resolution

**sourceproj**=*string* **\[required\]**  
Source projection

**sourcescale**=*string*  
Conversion factor from units to meters in source projection

Default: *1*

**destproj**=*string*  
Destination projection, defaults to this location's projection

**destscale**=*string*  
Conversion factor from units to meters in source projection

**maxcols**=*integer*  
Maximum number of columns for a tile in the source projection

Default: *1024*

**maxrows**=*integer*  
Maximum number of rows for a tile in the source projection

Default: *1024*

**overlap**=*integer*  
Number of cells tiles should overlap in each direction

Default: *0*

**separator**=*character*  
Field separator

Output field separator

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#output-format" class="toc">OUTPUT FORMAT</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.tileset* generates sets of tiles in another projection that cover a region in this projection with adequate resolution. By default the current region and its resolution are used, the bounds and resolution of another region can be used via the region option.

## <span id="notes">NOTES</span>

*r.tileset* does not make "optimal" tilings (as few tiles of the largest size less than the maximums). This means that from latitude longitude projection to an appropriate projection for a region, in the degenerate case, it may create tiles demanding up to twice the necessary information. Furthermore, generating a tiling near a divergant point of a source projection, such as the poles of a cylindrical source projections, results in divergence of the tile set.

Not generating "optimal" tilings may have another consequence; the aspect ratio of cells in the destination region will not necessarily carry over to the source region and generated tiles may have cells of strange aspect ratios. This might be a problem for some map request services presenting data in an inappropriate projection or with strict constraints on cell aspect ratio.

## <span id="output-format">OUTPUT FORMAT</span>

Each tile is listed on a separate line in the output. The lines are formatted as follows:

<div class="code">

    5|125|45|175|80|100

</div>

This is the default output format. It is the tile's minimum x coordinate, minimum y coordinate, maximum x coordinate, maximum y coordinate, width in cells, and height in cells separated by the "\|" character. The fields can be separated by a different character by changing the fs option.

<div class="code">

    w=5;s=125;e=45;n=175;cols=80;rows=100;

</div>

This is output in a format convenient for setting variables in a shell script.

<div class="code">

    bbox=5,125,45,175&width=80&height=100

</div>

This is output in a format convenient for requesting data from some http services.

## <span id="examples">EXAMPLES</span>

Generates tiles in latitude longitude that cover the current region, each tile will be less than 1024 cells high and 2048 cells across. The bounds and sizes of tiles in the output are separated by \| (pipe):

<div class="code">

    r.tileset sourceproj=+init=epsg:4326 maxrows=1024 maxcols=2048

</div>

Generates tiles in latitude longitude projection that cover the named region "ne-rio". The tiles will have 2 cells of overlap. The output format will be strings like the bbox requests for WMS servers:

<div class="code">

    r.tileset sourceproj=+init=epsg:4326 overlap=2 -w region=ne-rio

</div>

Generates tiles in the coordinate reference system of the project "IrishGrid". Each tile will be less than 300x400 cells in size, with 3 cells of overlap in the top and right sides of each tile. The output is in a format where each line is in shell script style. The substitution `` `g.proj -j project=IrishGrid` `` will only work in a unix style shell:

<div class="code">

    r.tileset sourceproj="`g.proj -j project=IrishGrid`" maxrows=400 maxcols=300 overlap=3 -g

</div>

## <span id="known-issues">KNOWN ISSUES</span>

- *r.tileset* does not know about meridians that "wrap-around" in projections.

## <span id="authors">AUTHORS</span>

Cedric Shock  
Updated for GRASS 7 by Martin Landa, CTU in Prague, Czech Republic

## SOURCE CODE

Available at: [r.tileset source code](https://github.com/OSGeo/grass/tree/main/scripts/r.tileset) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.tileset))

Latest change: Saturday Oct 03 09:55:51 2026 in commit: 0083972ede97356d6bdce7633dfc8fd50b3fbfcb

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
