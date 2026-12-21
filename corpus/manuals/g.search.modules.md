<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.search.modules*** - Search in GRASS modules using keywords

## KEYWORDS

[general](general.html), [modules](topic_modules.html), [search](keywords.html#search)

## SYNOPSIS

<div id="name">

**g.search.modules**  

</div>

**g.search.modules --help**  

<div id="synopsis">

**g.search.modules** \[-**anmkcgj**\] \[**keyword**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Display only modules where all keywords are available (AND), default: OR

**-n**  
Invert selection (logical NOT)

**-m**  
Search in manual pages too (can be slow)

**-k**  
Search only for the exact keyword in module keyword list

Instead of full text search, search only in actual keywords

**-c**  
Use colorized (more readable) output to terminal

**-g**  
Shell script format

**-j**  
JSON format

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

**keyword**=*string\[,*string*,...\]*  
Keyword to be searched

List all modules if not given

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

*g.search.module* searches for given keyword in GRASS modules name, description, keywords and optionally manpages, too. Also installed addons are considered in the search.

## <span id="notes">NOTES</span>

Multiple keywords may be specified, *g.search.modules* will search for all of them.

## <span id="examples">EXAMPLES</span>

Search all modules, where keywords *buffer* OR *clip* can be found:

<div class="code">

    g.search.modules keyword=buffer,clip

    r.circle
        keywords: raster,buffer,geometry,circle
        description: Creates a raster map containing concentric rings around a
                     given point.

    r.buffer.lowmem
        keywords: raster,buffer
        description: Creates a raster map showing buffer zones surrounding cells
                     that contain non-NULL category values. This is the low-
                     memory alternative to the classic r.buffer module.

    r.buffer
        keywords: raster,buffer
        description: Creates a raster map showing buffer zones surrounding cells
                     that contain non-NULL category values.

</div>

Search all modules, where keywords *overlay* AND *clip* can be found with some fancy terminal output (not shown here):

<div class="code">

    g.search.modules keyword=clip,overlay -a -c

    v.clip
        keywords: vector,clip,area
        description: Extracts features of input map which overlay features
                     of clip map.

    v.overlay
        keywords: vector,geometry,spatial
                  query,clip,difference,intersection,union
        description: Overlays two vector maps offering clip, intersection,
                     difference, symmetrical difference, union operators.

</div>

Search in manual pages as well:

<div class="code">

    g.search.modules -m keyword=kapri

    db.execute
        keywords: database,attribute table,SQL
        description: Executes any SQL statement. For SELECT statements use
                     'db.select'.

    db.select
        keywords: database,attribute table,SQL
        description: Selects data from attribute table. Performs SQL query
                     statement(s).

</div>

## <span id="see-also">SEE ALSO</span>

*[g.manual](g.manual.html)*

## <span id="authors">AUTHORS</span>

Jachym Cepicky, OpenGeoLabs s.r.o., Czech Republic: original author  
Anika Bettge, mundialis, Germany: addon search added

## SOURCE CODE

Available at: [g.search.modules source code](https://github.com/OSGeo/grass/tree/main/scripts/g.search.modules) ([history](https://github.com/OSGeo/grass/commits/main/scripts/g.search.modules))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
