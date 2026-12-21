<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.csv.clean*** - Creates a cleaned-up copy a CSV files  
Creates CSV files which are ready to used in GRASS GIS

## KEYWORDS

[miscellaneous](miscellaneous.html), [CSV](topic_CSV.html), [ASCII](keywords.html#ASCII)

## SYNOPSIS

<div id="name">

**m.csv.clean**  

</div>

**m.csv.clean --help**  

<div id="synopsis">

**m.csv.clean** **input**=*name* **separator**=*character* **output**=*name* **prefix**=*string* \[**recognized_date**=*string*\[,*string*,...\]\] \[**clean_date**=*string*\] **missing_names**=*string* \[**cell_clean**=*string*\[,*string*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**input**=*name* **\[required\]**  
Input CSV file to clean up

Name of input file

**separator**=*character* **\[required\]**  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *comma*

**output**=*name* **\[required\]**  
Clean CSV output file

Name for output file

**prefix**=*string* **\[required\]**  
Prefix for columns which don't start with a letter

Prefix itself must start with a letter of English alphabeth

Default: *col\_*

**recognized_date**=*string\[,*string*,...\]*  
Recognized date formats (e.g., %m/%d/%y)

For example, %m/%d/%Y,%m/%d/%y matches 7/30/2021 and 7/30/21

**clean_date**=*string*  
Format for new clean-up date

For example, %Y-%m-%d for 2021-07-30

Default: *date\_%Y-%m-%d*

**missing_names**=*string* **\[required\]**  
Names for the columns without a name in the header

If only one is provided, but more than one is need, underscore and column number is added

Default: *column*

**cell_clean**=*string\[,*string*,...\]*  
Operations to apply to non-header cells in the body of the document

If only one is provided, but more than one is need, underscore and column number is added

Options: *strip_whitespace, collapse_whitespace, date_format, none*

Default: *strip_whitespace,collapse_whitespace*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#in-grass-gis-shell" class="toc">In GRASS GIS shell</a>
  - <a href="#in-any-shell" class="toc">In any shell</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*m.csv.clean* reads a CSV (Comma Separated Value) file, cleans it, and writes a new CSV file. The separator for CSV is comma (`,`) by default, but it can be set to any single character such as semicolon (`;`), pipe (`|`), or tabulator.

## <span id="notes">NOTES</span>

Originally, the name for this module was supposed to be *m.csv.polish* and the module was to be accompanied with module named *m.csv.czech* for checking the state of the CSV.

## <span id="examples">EXAMPLES</span>

### <span id="in-grass-gis-shell">In GRASS GIS shell</span>

The following would apply all the default fixes to the the file `sampling_sites_raw.csv` and output a cleaned file `sampling_sites.csv`:

<div class="code">

    m.csv.clean input=sampling_sites_raw.csv output=sampling_sites.csv

</div>

### <span id="in-any-shell">In any shell</span>

The module is not using any information from the current location and mapset, so it is very easy to run it with an adhoc temporary location by executing a `grass --exec` command:

<div class="code">

    grass --tmp-project XY --exec m.csv.clean input=sampling_sites_raw.csv output=sampling_sites.csv

</div>

## <span id="see-also">SEE ALSO</span>

- *[v.in.csv](v.in.csv.html)* for an addon module for importing CSV as vector points with coordinate transformation,
- *[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html)* for importing CSV as vector points with different approach,
- *[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)* for an alternative CSV import using GDAL/OGR.

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU Center for Geospatial Analytics](https://cnr.ncsu.edu/geospatial)

## SOURCE CODE

Available at: [m.csv.clean source code](https://github.com/OSGeo/grass-addons/tree/src/misc/m.csv.clean) ([history](https://github.com/OSGeo/grass-addons/commits/src/misc/m.csv.clean))

Latest change: Friday Feb 27 14:40:02 2026 in commit: 1de1d5fe860cd77fea7826131f2a0d53da30426f

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
