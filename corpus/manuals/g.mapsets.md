<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.mapsets*** - Modifies or reports the user's current mapset search path.  
Affects the user's access to data existing under the other mapsets in the current project.

## KEYWORDS

[general](general.html), [settings](topic_settings.html), [project](keywords.html#project), [search path](keywords.html#search%20path)

## SYNOPSIS

<div id="name">

**g.mapsets**  

</div>

**g.mapsets --help**  

<div id="synopsis">

**g.mapsets** \[-**lps**\] **mapset**=*name*\[,*name*,...\] **operation**=*string* **format**=*name* \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List all available mapsets in alphabetical order

**-p**  
Print mapsets in current search path

**-s**  
Launch mapset selection GUI dialog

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

**mapset**=*name\[,*name*,...\]* **\[required\]**  
Name of mapset (default: current search path)

Name(s) of existing mapset(s) to add/remove or set

**operation**=*string* **\[required\]**  
Operation to be performed

Options: *set, add, remove*

Default: *add*

**format**=*name* **\[required\]**  
Output format

Options: *plain, json*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#selecting-mapsets-with-the-graphical-mapset-manager" class="toc">Selecting mapsets with the graphical mapset manager</a>
  - <a href="#print-available-mapsets" class="toc">Print available mapsets</a>
  - <a href="#add-new-mapset" class="toc">Add new mapset</a>
  - <a href="#overwrite-current-search-path" class="toc">Overwrite current search path</a>
  - <a href="#using-shortcuts-for-search-path" class="toc">Using shortcuts for search path</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.mapsets* modifies/prints the user's current mapset search path. For basic information about GRASS *mapset*, *project* and *data base* refer to [GRASS Quickstart](helptext.html).

A *mapset* holds a distinct set of data layers, each relevant to the same (or a subset of the same) geographic region, and each drawn in the same map coordinate system. At the outset of every GRASS session, the user identifies a GRASS data base, project (previously called location), and mapset that are to be the user's *current data base*, *current project*, and *current mapset* for the duration of the session; any maps created by the user during the session will be stored under the *current mapset* set at the session's outset (see *[g.mapset](g.mapset.html)* \[without an "s"\] and *[g.gisenv](g.gisenv.html)* for changing the mapset with a session).

The user can add, modify, and delete data layers that exist under their *current mapset*. Although the user can also *access* (i.e., use) data that are stored under *other* mapsets in the same GRASS project using the `mapname@mapsetname` notation or mapset search path, the user can only make permanent changes (create or modify data) located in the *current mapset*. The user's *mapset search path* lists the order in which other mapsets in the same GRASS project can be searched and their data accessed by the user. The user can modify the listing and order in which these mapsets are accessed by modifying the mapset search path; this can be done using the *g.mapsets* command. This program allows the user to use other's relevant map data without altering the original data layer, and without taking up disk space with a copy of the original map. The `mapname@mapsetname` notation may be used irrespective of the mapset search path, i.e., any map found in another mapset with sufficient *[g.access](g.access.html)* privileges may be called in such a manner.

*g.mapsets* shows the user available mapsets under the current GRASS project, lists mapsets to which the user currently has access, and lists the order in which accessible mapsets will be accessed by GRASS programs searching for data files. The user is then given the opportunity to add or delete mapset names from the search path, or modify the order in which mapsets will be accessed.

When the user specifies the name of a data base element file (e.g., a particular vector map, raster map, [imagery](i.group.html) group file, etc.) to a GRASS program, the program searches for the named file under each of the mapsets listed in the user's mapset search path in the order listed there until the program finds a file of the given name. Users can also specify a file by its mapset, to make explicit the mapset from which the file is to be drawn; e.g., the command:

<div class="code">

    g.copy raster=soils@PERMANENT,my_soils

</div>

ensures that a new file named `my_soils` is to be a copy of the file `soils` from the mapset PERMANENT.

In each project there is the special mapset **PERMANENT** included in the mapset search path, as this mapset typically contains base maps relevant to many applications. Often, other mapsets which contain sets of interpreted maps will be likewise included in the user's mapset search path. Suppose, for example, that the mapset *Soil_Maps* contains interpreted soils map layers to which the user wants access. The mapset *Soil_Maps* should then be included in the user's *search path* variable.

The *mapset search path* is saved as part of the current mapset. When the user works with that mapset in subsequent GRASS sessions, the previously saved mapset search path will be used (and will continue to be used until it is modified by the user with *g.mapsets*).

## <span id="notes">NOTES</span>

By default *g.mapsets* adds to the current *mapset search path* mapsets named by **mapset** option. Alternatively mapsets can be removed (**operation=remove**) from the search path or defined by **operation=set**.

Users can restrict others' access to their mapset files through use of *[g.access](g.access.html)*. Mapsets to which access is restricted can still be listed in another's mapset search path; however, access to these mapsets will remain restricted.

## <span id="examples">EXAMPLES</span>

### <span id="selecting-mapsets-with-the-graphical-mapset-manager">Selecting mapsets with the graphical mapset manager</span>

Using the **-s** flag, a convenient graphical mapset manager can be opened to select and deselect other mapsets (the actual mapset and the PERMANENT mapset are always selected):

<div class="code">

    g.mapsets -s

</div>

![](g_mapsets_gui.png)  

### <span id="print-available-mapsets">Print available mapsets</span>

All available mapsets in the current project can be printed out by

<div class="code">

    g.mapsets -l

    Available mapsets:
    PERMANENT user1 user2

</div>

Mapsets can be also printed out as json by setting the format option to "json" (**format="json"**).

<div class="code">

        g.mapsets format="json" -l

        {
          "mapsets": [
            "PERMANENT",
            "user1",
            "user2"
          ]
        }
      

</div>

### <span id="add-new-mapset">Add new mapset</span>

Add mapset 'user2' to the current mapset search path

<div class="code">

    g.mapsets mapset=user2 operation=add

</div>

The current mapset search path is changed accordingly

<div class="code">

    g.mapsets -p

    Accessible mapsets:
    user1 user2

</div>

### <span id="overwrite-current-search-path">Overwrite current search path</span>

Overwrite current search path

<div class="code">

    g.mapsets mapset=user1,PERMANENT operation=set

</div>

### <span id="using-shortcuts-for-search-path">Using shortcuts for search path</span>

The current mapset can be defined by a shortcut "." (dot)

<div class="code">

    g.mapsets mapset=.,PERMANENT operation=set

</div>

*Note:* The current mapset will be always included in the search path on the first position even if you change its position or omit the current mapset from the **mapset** option.

<div class="code">

    g.mapsets -p

    Accessible mapsets:
    user1 PERMANENT

</div>

## <span id="see-also">SEE ALSO</span>

*[g.access](g.access.html), [g.copy](g.copy.html), [g.gisenv](g.gisenv.html), [g.list](g.list.html), [g.mapset](g.mapset.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory  
Greg Koerper, ManTech Environmental Technology, Inc.  
Updated to GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [g.mapsets source code](https://github.com/OSGeo/grass/tree/main/general/g.mapsets) ([history](https://github.com/OSGeo/grass/commits/main/general/g.mapsets))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
