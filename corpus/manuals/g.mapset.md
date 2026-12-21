<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.mapset*** - Changes or reports current mapset.  
Optionally, creates new mapset or lists available mapsets in given project (location).

## KEYWORDS

[general](general.html), [settings](topic_settings.html), [project](keywords.html#project)

## SYNOPSIS

<div id="name">

**g.mapset**  

</div>

**g.mapset --help**  

<div id="synopsis">

**g.mapset** \[-**clp**\] **mapset**=*name* \[**project**=*name*\] \[**dbase**=*path*\] **format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Create mapset if it doesn't exist

**-l**  
List available mapsets and exit

**-p**  
Print current mapset and exit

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

**mapset**=*name* **\[required\]**  
Name of mapset (default: current search path)

Name of mapset where to switch

**project**=*name*  
Project (location) name

Project name (not path to project)

**dbase**=*path*  
GRASS database directory

Default: path to the current GRASS database

**format**=*name* **\[required\]**  
Output format

Options: *plain, json*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#print-the-name-of-the-current-mapset" class="toc">Print the name of the current mapset</a>
  - <a href="#list-available-mapsets" class="toc">List available mapsets</a>
  - <a href="#change-the-current-mapset" class="toc">Change the current mapset</a>
  - <a href="#create-a-new-mapset" class="toc">Create a new mapset</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.mapset* changes the current working mapset, project (formerly known as location), or GISDBASE (directory with one or more projects).

With *g.mapset*, the shell history (i.e. `.bash_history` file of the initial project will be used to record the command history.

## <span id="notes">NOTES</span>

By default, the shell continues to use the history for the old mapset. To change this behaviour the history can be switched to record in the new mapset's history file as follows:

<div class="code">

    # bash example
    history -w
    history -r /"$GISDBASE/$LOCATION/$MAPSET"/.bash_history
    HISTFILE=/"$GISDBASE/$LOCATION/$MAPSET"/.bash_history

</div>

## <span id="examples">EXAMPLES</span>

### <span id="print-the-name-of-the-current-mapset">Print the name of the current mapset</span>

To print the name of the current mapset, use the **-p** command as shown below:

<div class="code">

    g.mapset -p

</div>

### <span id="list-available-mapsets">List available mapsets</span>

To list available mapsets, use the **-l** command as shown below:

<div class="code">

    g.mapset -l

</div>

This should list all the mapsets, such as: "landsat new PERMANENT user1."

### <span id="change-the-current-mapset">Change the current mapset</span>

To change the current mapset to "user1" use the following command:

<div class="code">

    g.mapset mapset=user1 project=nc_spm_08_grass7

</div>

You should receive the following message: "Mapset switched. Your shell continues to use the history for the old mapset."

### <span id="create-a-new-mapset">Create a new mapset</span>

To create a new mapset, use the **-c** tag as shown below:

<div class="code">

    g.mapset -c mapset=new project=nc_spm_08_grass7

</div>

## <span id="see-also">SEE ALSO</span>

*[g.gisenv](g.gisenv.html), [g.mapsets](g.mapsets.html)*

## <span id="author">AUTHOR</span>

Radim Blazek

## SOURCE CODE

Available at: [g.mapset source code](https://github.com/OSGeo/grass/tree/main/general/g.mapset) ([history](https://github.com/OSGeo/grass/commits/main/general/g.mapset))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
