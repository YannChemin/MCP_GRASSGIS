<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.message*** - Prints a message, warning, progress info, or fatal error in the GRASS way.  
This module should be used in scripts for messages served to user.

## KEYWORDS

[general](general.html), [support](topic_support.html), [scripts](keywords.html#scripts)

## SYNOPSIS

<div id="name">

**g.message**  

</div>

**g.message --help**  

<div id="synopsis">

**g.message** \[-**wedpiv**\] **message**=*string* \[**debug**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
Print message as warning

**-e**  
Print message as fatal error

**-d**  
Print message as debug message

**-p**  
Print message as progress info

**-i**  
Print message in all modes except of quiet mode

Message is printed on GRASS_VERBOSE\>=1

**-v**  
Print message only in verbose mode

Message is printed only on GRASS_VERBOSE\>=3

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

**debug**=*integer*  
Level to use for debug messages

Options: *0-5*

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#usage-in-python-scripts" class="toc">Usage in Python scripts</a>
  - <a href="#verbosity-levels" class="toc">VERBOSITY LEVELS</a>
  - <a href="#debug-levels" class="toc">DEBUG LEVELS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.message* prints a message, warning, progress info, or fatal error in the GRASS way. This program is to be used in Shell/Perl/Python scripts, so the author does not need to use the `echo` program. The advantage of *g.message* is that it formats messages just like other GRASS modules do and that its functionality is influenced by the `GRASS_VERBOSE` and `GRASS_MESSAGE_FORMAT` environment variables.

The program can be used for standard informative messages as well as warnings (**-w** flag) and fatal errors (**-e** flag). For debugging purposes, the **-d** flag will cause *g.message* to print a debugging message at the given level.

## <span id="notes">NOTES</span>

Messages containing "`=`" must use the full **message=** syntax so the parser doesn't get confused.

If you want a long message (multi-line) to be dealt with as a single paragraph, use a single call to *g.message* with text split in the script using the backslash as the last character. (In shell scripts don't close the "quote")

A blank line may be obtained with

<div class="code">

    g.message message=""

</div>

Redundant whitespace will be stripped away.

It's advisable to single quote the messages that are to be printed literally. It prevents a number of characters (most notably, space and the dollar sign '`$`') from being treated specifically by the shell.

When it is necessary to include, for example, a variable's value as part of the message, the double quotes may be used, which do not deprive the dollar sign of its special variable-expansion powers.

While it is known that the interactive Bash instances may treat the exclamation mark '`!`' character specifically (making single quoting of it necessary), it shouldn't be the case for the non-interactive instances of Bash. Nonetheless, to avoid context-based confusion later on you are encouraged to single-quote messages that do not require `$VARIABLE` expansion.

### <span id="usage-in-python-scripts">Usage in Python scripts</span>

[GRASS Python Scripting Library](https://grass.osgeo.org/grass-devel/manuals/libpython/) defines special wrappers for *g.message*.

- `debug()` for `g.message -d`
- `error()` for `g.message -e`
- `fatal()` for `g.message -e` + `exit()`
- `info()` for `g.message -i`
- `message()` for `g.message`
- `verbose()` for `g.message -v`
- `warning()` for `g.message -w`

Note: The Python tab in the *wxGUI* can be used for entering the following sample code:

<div class="code">

    import grass.script as gcore

    gcore.warning("This is a warning")

</div>

is identical with

<div class="code">

    g.message -w message="This is a warning"

</div>

### <span id="verbosity-levels">VERBOSITY LEVELS</span>

Controlled by the "`GRASS_VERBOSE`" environment variable. Typically this is set using the **--quiet** or **--verbose** command line options.

- 0 - only errors and warnings are printed
- 1 - progress messages are printed
- 2 - all module messages are printed
- 3 - additional verbose messages are printed

### <span id="debug-levels">DEBUG LEVELS</span>

Controlled by the "`DEBUG`" GRASS *gisenv* variable (set with *[g.gisenv](g.gisenv.html)*).  
Recommended levels:

- 1 - message is printed once or few times per module
- 3 - each row (raster) or line (vector)
- 5 - each cell (raster) or point (vector)

## <span id="examples">EXAMPLES</span>

This basic example prints the message "hello" in the console:

<div class="code">

    g.message message="hello"

</div>

To print a message as an error message use the **-e** flag:

<div class="code">

    g.message -e message="my error"

</div>

To print a message highlighted as a debug message ("D0/0: debug") in the console, use the **-d** flag. Optionally the debug level can be defined (see also [g.gisenv](g.gisenv.html) for details):

<div class="code">

    # Levels: (recommended levels)
    #   0 - silence
    #   1 - message is printed once or few times per module
    #   3 - each row (raster) or line (vector)
    #   5 - each cell (raster) or point (vector)
    g.message -d message="debug" debug=0

</div>

To print a message highlighted as a warning message ("WARNING: my warning") in the console, use the **-w** flag:

<div class="code">

    g.message -w message="my warning"

</div>

## <span id="see-also">SEE ALSO</span>

*[GRASS variables and environment variables](variables.html)*  
*[g.gisenv](g.gisenv.html), [g.parser](g.parser.html)*

## <span id="author">AUTHOR</span>

Jachym Cepicky

## SOURCE CODE

Available at: [g.message source code](https://github.com/OSGeo/grass/tree/main/general/g.message) ([history](https://github.com/OSGeo/grass/commits/main/general/g.message))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
