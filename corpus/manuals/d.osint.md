<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.osint*** - Query and display OSINT geographic observations from the local OSINTDB GeoPackage.

## KEYWORDS

[display](display.html), [vector](topic_vector.html), [OSINT](keywords.html#OSINT)

## SYNOPSIS

<div id="name">

**d.osint**  

</div>

**d.osint --help**  

<div id="synopsis">

**d.osint** \[-**o**\] \[**gpkg**=*string*\] \[**scheme**=*string*\] \[**search**=*string*\] \[**group**=*string*\[,*string*,...\]\] \[**subgroup**=*string*\[,*string*,...\]\] \[**subsubgroup**=*string*\[,*string*,...\]\] \[**type**=*string*\[,*string*,...\]\] \[**output**=*name*\] \[**format**=*string*\] \[**size**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Override dataset projection check (passed through to v.in.ogr)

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

**gpkg**=*string*  
Defaults to ~/OSINTDB/osint.gpkg

Path to the OSINTDB GeoPackage

**scheme**=*string*  
Vocabulary to search under (used together with search=)

Options: *OSM, NATO, UNOCHA*

**search**=*string*  
Substring to match within the chosen scheme, e.g. "Airfield"

**group**=*string\[,*string*,...\]*  
Filter by canonical taxonomy group(s)

**subgroup**=*string\[,*string*,...\]*  
Filter by canonical taxonomy subgroup(s)

**subsubgroup**=*string\[,*string*,...\]*  
Filter by canonical taxonomy subsubgroup(s)

**type**=*string\[,*string*,...\]*  
Filter by canonical taxonomy type(s)

**output**=*name*  
Name for the imported vector map

Default: *osint*

**format**=*string*  
symbols renders each category with its icon; attributes only prints the matching attribute table

Options: *symbols, attributes*

Default: *symbols*

**size**=*integer*  
Symbol size in format=symbols mode

Default: *20*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.osint* queries and displays OSINT geographic observations from a local OSINTDB GeoPackage (see the *osintscraper* project's `AI_README.md` for the database's schema and how it's populated). Observations can be searched under any of three vocabularies:

- **OSM** -- the canonical OpenStreetMap tag the observation's category was derived from (e.g. `military=airfield`),
- **NATO** -- an APP-6D-style placement (Symbol Set 20 "Installation", Symbol Set 25 "Control Measure"),
- **UNOCHA** -- a placement within OCHA's published humanitarian icon categories (Energy, Safety & Security, Emergency Telecommunications, ...).

Matching observations are imported into a GRASS vector map with *v.in.ogr*, then either printed as an attribute table (**format=attributes**) or rendered with each category's own icon (**format=symbols**, the default). Icons are converted from SVG to GRASS's native symbol format ahead of time (see *osintscraper*'s `core/svg2grass.py` / the standalone `svg2grasssymbol` tool) and are installed into `$GISBASE/etc/symbol/osint/` the first time they're needed, since GRASS's *d.vect* `icon=` only accepts symbols already present there.

## <span id="notes">NOTES</span>

- **scheme** and **search** must be given together (or not at all); omitting both imports/renders every observation matching the group/subgroup/subsubgroup/type filters, if any, or the whole database otherwise.
- **group**/**subgroup**/**subsubgroup**/**type** filter on the canonical (OSM-derived) taxonomy directly and can be combined with **scheme**/**search** (the two filters are ANDed together).
- With **format=symbols**, one *d.vect* call is issued per distinct category present in the result set, so mixed-category results render with the correct icon per point rather than a single icon for everything.
- A category with no registered icon falls back to GRASS's built-in `basic/x` symbol rather than failing the whole render.

## <span id="examples">EXAMPLES</span>

Show every military installation as icons on the current display:

<div class="code">

    d.mon start=cairo
    d.osint scheme=NATO search=Installation

</div>

Print the attribute table for every checkpoint/border-control observation, without rendering anything:

<div class="code">

    d.osint group=Military subgroup=Checkpoints format=attributes

</div>

Render only power infrastructure, searching under the humanitarian vocabulary:

<div class="code">

    d.osint scheme=UNOCHA search=Energy size=15

</div>

## <span id="see-also">SEE ALSO</span>

*[v.in.ogr](v.in.ogr.html), [d.vect](d.vect.html), [v.db.select](v.db.select.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [d.osint source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/d.osint) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/d.osint))

Accessed: Wednesday Dec 02 18:25:04 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
