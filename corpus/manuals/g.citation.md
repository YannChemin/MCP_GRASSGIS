<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.citation*** - Provide scientific citation for GRASS modules and add-ons.

## KEYWORDS

[general](general.html), [metadata](topic_metadata.html), [citation](keywords.html#citation)

## SYNOPSIS

<div id="name">

**g.citation**  

</div>

**g.citation --help**  

<div id="synopsis">

**g.citation** \[-**ads**\] \[**module**=*string*\] **format**=*string* \[**style**=*string*\] \[**vertical_separator**=*string*\] \[**output**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Provide citations for all modules

**-d**  
Add GRASS GIS as dependency to citation

Add GRASS GIS as dependency, reference, or additional citation to the citation of a module if applicable for the format (currently only CFF)

**-s**  
Skip errors, provide warning only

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

**module**=*string*  
GRASS GIS module to be cited

**format**=*string* **\[required\]**  
Citation format or style

Options: *bibtex, cff, json, pretty-json, csl-json, citeproc, chicago-footnote, dict, plain*

Default: *bibtex*

**bibtex**: BibTeX

**cff**: Citation File Format

**json**: JSON

**pretty-json**: Pretty printed JSON

**csl-json**: Citation Style Language JSON (citeproc JSON) format

**citeproc**: Use the citeproc-py library to create the citation (CSL)

**chicago-footnote**: Chicago style for footnotes

**dict**: Pretty printed Python dictionary

**plain**: Plain text

**style**=*string*  
Citation style for the citeproc formatter (CSL)

Default: *harvard1*

**vertical_separator**=*string*  
Separator of individual citation records

Inserted before each item

**output**=*name*  
Path of the output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#formats" class="toc">Formats</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.citation* - creates citation or metadata based on documentation of a given module.

### <span id="formats">Formats</span>

#### Citation File Format

[Citation File Format](https://citation-file-format.github.io/) (CFF) is a YAML based format for citations, specifically CITATION files to be included with software or code as `CITATION.cff`.

#### JSON

Currently, the keys and the overall structure are subject to change, but the plan is to stabilize it or to provide existing metadata format in JSON. Pretty-printed version is good, e.g., for saving into files, while the other, compact version is good for further processing.

#### Pretty printed Python dictionary

This format is essentially a dump of the internal data structure holding the citation entry. It should not be used in scripts, i.e. further parsed, for that there are other formats such as JSON. When this is advantageous is exploring what information the module was able to acquire for the citation.

## <span id="notes">NOTES</span>

- Don't use the `format=dict` for further processing. It is meant for exploration of what information the module acquired.
- The structure of the JSON output is yet not guaranteed.

## <span id="examples">EXAMPLES</span>

<div class="code">

    g.citation module=v.select format=plain

</div>

<div class="code">

    g.citation f=pretty-json -a -s | grep '"name": ' | sort | uniq

</div>

<div class="code">

    g.citation -s format=citeproc vsep="< p>" -a > all.html

</div>

## <span id="known-issues">KNOWN ISSUES</span>

- More output formats or styles are needed. The following formats were suggested so far: `csl,datacite,dublincore,json-ld,narcxml`
- The structure of the JSON output is not guaranteed. It reflects the internal structure (only the empty entries are removed).
- Version and date in CFF output are incomplete.

## <span id="see-also">SEE ALSO</span>

*[g.search.module](https://grass.osgeo.org/grass-stable/manuals/g.search.module.html)*

## <span id="authors">AUTHORS</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/) (ORCID: 0000-0001-5566-9236)  
Peter Loewe (ORCID: 0000-0003-2257-0517)  
Markus Neteler, [mundialis](https://www.mundialis.de) (ORCID: 0000-0003-1916-1966)

## SOURCE CODE

Available at: [g.citation source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.citation) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.citation))

Latest change: Thursday Sep 17 09:20:44 2026 in commit: 5a189aa7e61e459174e3c122c305ca0b7883c462

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
