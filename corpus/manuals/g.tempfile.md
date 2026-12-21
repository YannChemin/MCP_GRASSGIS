<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.tempfile*** - Creates a temporary file and prints it's file name.

## KEYWORDS

[general](general.html), [support](topic_support.html), [scripts](keywords.html#scripts)

## SYNOPSIS

<div id="name">

**g.tempfile**  

</div>

**g.tempfile --help**  

<div id="synopsis">

**g.tempfile** \[-**d**\] **pid**=*integer* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Dry run - don't create a file, just prints it's file name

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

**pid**=*integer* **\[required\]**  
Process id to use when naming the tempfile

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.tempfile* is designed for shell scripts that need to use large temporary files. GRASS provides a mechanism for temporary files that does not depend on `/tmp/`. GRASS temporary files are created in the data base with the assumption that there will be enough space under the data base for large files. GRASS periodically removes temporary files that have been left behind by programs that failed to remove them before terminating.

*g.tempfile* creates an unique file and prints the name. The user is required to provide a process-id which will be used as part of the name of the file. Most Unix shells provide a way to get the process id of the current shell. For `/bin/sh` and `/bin/csh` this is `$$`. It is recommended that `$$` be specified as the process-id for *g.tempfile*.

## <span id="example">EXAMPLE</span>

For `/bin/sh` scripts the following syntax should be used:

<div class="code">

    temp1=`g.tempfile pid=$$`
    temp2=`g.tempfile pid=$$`

</div>

For `/bin/csh` scripts, the following can be used:

<div class="code">

    set temp1=`g.tempfile pid=$$`
    set temp2=`g.tempfile pid=$$`

</div>

## <span id="notes">NOTES</span>

Each call to *g.tempfile* creates a different (i.e. unique) name. Although GRASS does eventually get around to removing tempfiles that have been left behind, the programmer should make every effort to remove these files. They often get large and take up disk space. If you write `/bin/sh` scripts, learn to use the `/bin/sh` related `trap` command. If you write `/bin/csh` scripts, learn to use the `/bin/csh` related `onintr` command.

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [g.tempfile source code](https://github.com/OSGeo/grass/tree/main/general/g.tempfile) ([history](https://github.com/OSGeo/grass/commits/main/general/g.tempfile))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
