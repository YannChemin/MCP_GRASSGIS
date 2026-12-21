<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.findfile*** - Searches for GRASS data base files and sets variables for the shell.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [scripts](keywords.html#scripts)

## SYNOPSIS

<div id="name">

**g.findfile**  

</div>

**g.findfile --help**  

<div id="synopsis">

**g.findfile** \[-**nlt**\] **element**=*string* **file**=*string* \[**mapset**=*string*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Do not add quotes

Ignored when format is set to JSON

**-l**  
List available elements and exit

**-t**  
Return code 0 when file found, 1 otherwise

Behave like the test utility, 0 for true, 1 for false, no output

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

**element**=*string* **\[required\]**  
Name of an element

**file**=*string* **\[required\]**  
Name of an existing map

**mapset**=*string*  
Name of a mapset (default: search path)

'.' for current mapset

**format**=*name* **\[required\]**  
Output format

Options: *shell, json*

Default: *shell*

**shell**: shell script style output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#shell" class="toc">SHELL</a>
  - <a href="#python" class="toc">PYTHON</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.findfile* is designed for Bourne shell or Python scripts that need to search for mapset *elements*, including: raster, vector maps, region definitions and *[imagery](i.group.html)* groups.

The list of **element** names to search for is not fixed; any subdirectory of the mapset directory is a valid **element** name.

However, the user can find the list of standard GRASS **element** names in the file `$GISBASE/etc/element_list`. This is the file which *[g.remove](g.remove.html)*, *[g.rename](g.rename.html)* and *[g.copy](g.copy.html)* use to determine which files need to be deleted/renamed/copied for a given entity type.

## <span id="notes">NOTES</span>

*g.findfile* writes four lines to standard output:

<div class="code">

    name='file_name'
    mapset='mapset_name'
    file='unix_filename'
    fullname='grass_fullname'

</div>

The output is *Bash* commands to set the variable *name* to the GRASS data base file name, *mapset* to the mapset in which the file resides, and *file* to the full UNIX path name for the named file. These variables may be set in the *Bash* as follows:

<div class="code">

    eval `g.findfile element=name mapset=name file=name`

</div>

## <span id="examples">EXAMPLES</span>

### <span id="shell">SHELL</span>

**Raster map example:**

<div class="code">

    eval `g.findfile element=cell file=elevation`

</div>

If the specified file (here: raster map) does not exist, the variables will be set as follows:

<div class="code">

    name=
    mapset=
    fullname=
    file=

</div>

The following is a way to test for this case:

<div class="code">

    if [ ! "$file" ]
    then
        exit 1
    fi

</div>

**Vector map example (including error message):**

<div class="code">

    eval `g.findfile element=vector file="$G_OPT_V_INPUT"`
    if [ ! "$file" ] ; then
       g.message -e "Vector map <$G_OPT_V_INPUT> not found"
       exit 1
    fi

</div>

### <span id="python">PYTHON</span>

See *[Python Scripting Library](https://grass.osgeo.org/grass-devel/manuals/libpython/)* for more info.

Note: The Python tab in the *wxGUI* can be used for entering the following code:

<div class="code">

    import grass.script as gcore

    gcore.find_file('elevation', element = 'cell')

</div>

## <span id="see-also">SEE ALSO</span>

*[g.filename](g.filename.html), [g.gisenv](g.gisenv.html), [g.mapsets](g.mapsets.html), [g.parser](g.parser.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [g.findfile source code](https://github.com/OSGeo/grass/tree/main/general/g.findfile) ([history](https://github.com/OSGeo/grass/commits/main/general/g.findfile))

Latest change: Friday Oct 30 10:13:18 2026 in commit: 980e9382bc82e6f7bf82eabea49c4dc95fa87af2

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
