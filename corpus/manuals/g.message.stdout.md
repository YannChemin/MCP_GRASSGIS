<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.message.stdout*** - Prints a message to stdout  
This module writes a message to stdout.

## KEYWORDS

[general](general.html), [support](topic_support.html), [scripts](keywords.html#scripts)

## SYNOPSIS

<div id="name">

**g.message.stdout**  

</div>

**g.message.stdout --help**  

<div id="synopsis">

**g.message.stdout** **message**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**message**=*string* **\[required\]**  
Text of the message to be printed

Message is printed on GRASS_VERBOSE\>=2

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#write-message-to-stdout" class="toc">Write message to stdout</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.message.stdout* is a module which writes a message to stdout instead of the default stderr used by *g.message*.

## <span id="examples">EXAMPLES</span>

### <span id="write-message-to-stdout">Write message to stdout</span>

<div class="code">

    g.message.stdout message="Hello World"

</div>

## <span id="see-also">SEE ALSO</span>

*[g.message](https://grass.osgeo.org/grass-stable/manuals/g.message.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [g.message.stdout source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/g.message.stdout) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/g.message.stdout))

Latest change: Tuesday Sep 15 16:03:57 2026 in commit: a18bd0b6a701969817ddec8f87d642d4de638a96

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
