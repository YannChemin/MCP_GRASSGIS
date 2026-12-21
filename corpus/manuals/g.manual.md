<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.manual*** - Displays the manual pages of GRASS modules.

## KEYWORDS

[general](general.html), [manual](topic_manual.html), [help](keywords.html#help)

## SYNOPSIS

<div id="name">

**g.manual**  

</div>

**g.manual --help**  

<div id="synopsis">

**g.manual** \[-**itmo**\] **entry**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Display index

**-t**  
Display topics

**-m**  
Display as MAN text page instead of HTML page in browser

**-o**  
Display online manuals instead of locally installed

Use online manuals available at https://grass.osgeo.org website. This flag has no effect when displaying MAN text pages.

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

**entry**=*string* **\[required\]**  
Manual entry to be displayed

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.manual* displays the manual pages of GRASS in HTML and MAN format.

## <span id="notes">NOTES</span>

The name of the browser is defined in the environment variable `GRASS_HTML_BROWSER`. For most platforms this should be an executable in your PATH, or the full path to an executable. See [variables](variables.html) for details.

## <span id="examples">EXAMPLES</span>

Show index page in the browser.

<div class="code">

    g.manual -i

</div>

Show manual page of *[d.vect](d.vect.html)* module in the browser.

<div class="code">

    g.manual d.vect

</div>

Show module manual page in terminal.

<div class="code">

    g.manual -m d.vect

</div>

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [g.manual source code](https://github.com/OSGeo/grass/tree/main/scripts/g.manual) ([history](https://github.com/OSGeo/grass/commits/main/scripts/g.manual))

Latest change: Sunday Sep 06 03:48:50 2026 in commit: a36e18475be2551f5f01313f3430e61cf6e0237b

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
