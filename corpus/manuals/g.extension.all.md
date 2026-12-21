<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.extension.all*** - Rebuilds or removes all locally installed GRASS Addons extensions.  
By default only extensions built against different GIS Library are rebuilt.

## KEYWORDS

[general](general.html), [installation](topic_installation.html), [extensions](keywords.html#extensions)

## SYNOPSIS

<div id="name">

**g.extension.all**  

</div>

**g.extension.all --help**  

<div id="synopsis">

**g.extension.all** \[-**f**\] \[**operation**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Force operation (required for removal)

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

**operation**=*string*  
Operation to be performed

Options: *rebuild, remove*

Default: *rebuild*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.extension.rebuild.all* reinstalls and updates all locally installed GRASS Addons extensions in local GRASS installation. The extensions can be installed by *[g.extension](g.extension.html)*. List of locally installed extensions can be printed by `g.extension -a`.

## <span id="examples">EXAMPLES</span>

Rebuild locally installed extensions which were built against different GIS Library (see `g.version -r`)

<div class="code">

    g.extension.rebuild.all

</div>

Force to rebuild all locally installed extensions

<div class="code">

    g.extension.rebuild.all -f

</div>

## <span id="see-also">SEE ALSO</span>

*[g.extension](g.extension.html)*

See also [GRASS Addons](https://grasswiki.osgeo.org/wiki/GRASS_AddOns) wiki page.

## <span id="author">AUTHOR</span>

Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [g.extension.all source code](https://github.com/OSGeo/grass/tree/main/scripts/g.extension.all) ([history](https://github.com/OSGeo/grass/commits/main/scripts/g.extension.all))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
