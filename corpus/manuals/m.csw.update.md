<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.csw.update*** - Update catalogue service for the web connections resources candidates.

## KEYWORDS

[connections resources](connections_resources.html), [csw](topic_csw.html), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**m.csw.update**  

</div>

**m.csw.update --help**  

<div id="synopsis">

**m.csw.update** \[-**aivnpswlxck**\] \[**spreadsheet**=*name*\] \[**url**=*string*\] **xml**=*name* **xsd**=*name* **timeout**=*timeout* \[**separator**=*separator*\] \[**proxy**=*proxy*\[,*proxy*,...\]\] \[**header**=*header*\[,*header*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Print all active (valid and active) CSW connections resources only

**-i**  
Print not active CSW connections resources only

**-v**  
Print valid CSW connections resources URLs

**-n**  
Print not valid CSW connections resources URLs

**-p**  
Print all new CSW connections (valid/not valid, active/not active) resources with following format '{Country}, {Governmental level}, {API provider}: {URL}'

**-s**  
Print new CSW connections resources summary info

**-w**  
Print default spreadsheet file URL

**-l**  
Print default local spreadsheet file URL

**-x**  
Validate CSW connections resources XML file against XSD schema

**-c**  
Remove and print not active CSW connection resources from XML file

**-k**  
Remove and print not valid CSW connections resources from XML file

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

**spreadsheet**=*name*  
Path to spreadsheet file (ODS format)

Default: *API-cases.ods*

**url**=*string*  
Spreadsheet file URL

**xml**=*name* **\[required\]**  
Path to CSW connections resources XML file

Default: *connections_resources.xml*

**xsd**=*name* **\[required\]**  
Path to CSW connections resources validation schema XSD file

Default: *connections_resources.xsd*

**timeout**=*timeout* **\[required\]**  
Timeout for checking if CSW connections resources URL is active

Default: *10*

**separator**=*separator*  
Separator inside connections resources item string '{Name}{Separator}{URL}' (print only), use "separator"

Default: *': '*

**proxy**=*proxy\[,*proxy*,...\]*  
Set the proxy with: "http=\<value\>,ftp=\<value\>"

**header**=*header\[,*header*,...\]*  
Set the header with: "User-Agent=\<value\>,Accept=\<value\>"

Default: *User-Agent=Mozilla/5.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#writing-new-connections-resources-candidates" class="toc">Writing new connections resources candidates</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*m.csw.update* updates the CSW connections resource XML file (required by the *g.gui.cswbrowser* and *g.gui.metadata* modules). If the **-p** flag is used only printing instead of writing is done.

The module also allows validate the connections resources XML file against XSD schema, remove invalid and not active CSW connections resources candidates.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see the [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

Stored new connections resources candidates are only those being active and valid.

### <span id="writing-new-connections-resources-candidates">Writing new connections resources candidates</span>

Default source of the new candidates is a spreadsheet file (\*.ods), which is to be stored in the module's *config/* directory. It is possible to use the updated document directly from the web address, see **-w** flag.

## <span id="examples">EXAMPLES</span>

Import and store new resources connections candidates (default):

<div class="code">

    m.csw.update url=API-cases.ods

</div>

Store new resources connections candidates along with printing a summary info:

<div class="code">

    m.csw.update -s

</div>

Print only all new connections resources candidates (with following format *'{Country}, {Governmental level}, {API provider}: {URL}'*) with summary info:

<div class="code">

    m.csw.update -ps

</div>

Print only active new connections resources candidates with summary info:

<div class="code">

    m.csw.update -pas

</div>

Validate the default connections resources XML file against XSD schema plus validate individual CSW connection resources (remove and print non active CSWs):

<div class="code">

    m.csw.update -xc

</div>

## <span id="see-also">SEE ALSO</span>

*[g.gui.cswbrowser](g.gui.cswbrowser.html), [g.gui.metadata](g.gui.metadata.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="author">AUTHOR</span>

Tomas Zigo

## SOURCE CODE

Available at: [m.csw.update source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/m.csw.update) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/m.csw.update))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
