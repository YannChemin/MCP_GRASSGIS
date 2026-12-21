<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mask.status*** - Reports presence or absence of a raster mask  
Provides information about the presence of a 2D raster mask as text output or return code

## KEYWORDS

[raster](raster.html), [mask](topic_mask.html), [reclassification](keywords.html#reclassification)

## SYNOPSIS

<div id="name">

**r.mask.status**  

</div>

**r.mask.status --help**  

<div id="synopsis">

**r.mask.status** \[-**t**\] \[**format**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Return code 0 when mask present, 1 otherwise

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

**format**=*string*  
Format for reporting

Options: *plain, json, shell, yaml*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

**shell**: Shell script style output

**yaml**: YAML (human-friendly data serialization language)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#generate-json-output" class="toc">Generate JSON output</a>
  - <a href="#use-as-the-test-utility" class="toc">Use as the test utility</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.mask.status* reports information about the 2D raster mask and its status. The tool reports whether the mask is present or not. For both active and inactive mask, the tool reports a full name of the raster (name including the mapset) which represents or would represent the mask. It can also report full name of the underlying raster if the mask is reclassified from another raster. The tool can be used to check if the mask is currently set (`present` boolean in JSON), what is raster name used to represent the mask (`name` string in JSON), and whether the raster is reclassifed from another (`is_reclass_of` string or null in JSON). YAML and shell script style outputs are following the JSON output if possible. The plain text format outputs multi-line human-readable information in natural language.

With the **-t** flag, no output is printed, instead a return code is used to indicate presence or absence. The convention is the same same the POSIX *test* utility, so *r.mask.status* returns 0 when the mask is present and 1 otherwise.

## <span id="examples">EXAMPLES</span>

### <span id="generate-json-output">Generate JSON output</span>

To generate JSON output in Bash, use the **format** option:

<div class="code">

    r.mask.status format=json

</div>

In Python, use:

<div class="code">

    import grass.script as gs
    gs.parse_command("r.mask.status", format="json")

</div>

This returns a dictionary with keys `present`, `full_name`, and `is_reclass_of`.

### <span id="use-as-the-test-utility">Use as the test utility</span>

The POSIX *test* utility uses return code 0 to indicate presence and 1 to indicate absence of a file, so testing existence of a file with `test -f` gives return code 0 when the file exists. *r.mask.status* can be used in the same with the **-t** flag:

<div class="code">

    r.mask.status -t

</div>

In a Bash script:

<div class="code">

    # Bash
    if r.mask.status -t; then
        echo "Masking is active"
    else
        echo "Masking is not active"
    fi

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mask](r.mask.html), [g.region](g.region.html)*

## <span id="authors">AUTHORS</span>

Vaclav Petras, NC State University, Center for Geospatial Analytics

## SOURCE CODE

Available at: [r.mask.status source code](https://github.com/OSGeo/grass/tree/main/raster/r.mask.status) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.mask.status))

Latest change: Friday Oct 30 10:13:18 2026 in commit: 980e9382bc82e6f7bf82eabea49c4dc95fa87af2

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
