<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.natura2000*** - importing of Natura 2000 spatial data of protected areas

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html)

## SYNOPSIS

<div id="name">

**v.in.natura2000**  

</div>

**v.in.natura2000 --help**  

<div id="synopsis">

**v.in.natura2000** \[-**lbmhst**\] **input**=*name* \[**output**=*name*\] \[**sitetype**=*string*\] \[**habitat_code**=*string*\] \[**species_code**=*string*\] \[**biogeographic_region**=*string*\] \[**member_state**=*string*\] \[**existing_layer**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Print available layer

**-b**  
Print list of biogeographic regions

**-m**  
Print list of EU member states codes

**-h**  
Print list of habitats of community interest

**-s**  
Print list of species of community interest

**-t**  
Print list of protected area site types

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
Name of input file

**output**=*name*  
name of imported spatial data set

**sitetype**=*string*  
Select site type of input (A, B or C)

**habitat_code**=*string*  
Select habitat code of input

**species_code**=*string*  
Select species of input

**biogeographic_region**=*string*  
Select biogeographic region of input

**member_state**=*string*  
Select member state of input

**existing_layer**=*string*  
Import of existing layer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#important-notes" class="toc">Important notes</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.natura2000* imports [Natura 2000 protected areas](https://www.eea.europa.eu/data-and-maps/data/ds_resolveuid/52E54BF3-ACDB-4959-9165-F3E4469BE610). The tool is implemented for the sqlite/spatialite version of this data (size \> 1 GB). Listing und import operations of *v.in.natura2000* may be slow due to the huge data file size. Listing (already availabe layers, biogeographic regions, EU member states codes, habitat codes, species codes, protected area site types) and importing (all data, protected areas of a defined habitat/species/member states/biogeographic region) is limited to some small selection of wide range of possible cases.

### <span id="important-notes">Important notes</span>

Topological correctness of the input data is not guaranteed, overlapping of (many) polygones may occur. According to GRASS GIS topological model, imported data may have more layers in case of overlapping polygones . The sqlite/spatialite data is shipped in EPSG:3035 projection. The script uses [pyspatialite](https://pypi.org/project/pyspatialite/3.0.1-alpha-0) for connecting to the sqlite/spatialite database.

With the database update by end 2015 the column *PERCENTAGE_COVER* in the HABITATS table was renamed to *PERCENTAGECOVER*. The addon script was adapted accordingly; for Natura 2000 database versions \< 2015, the column has to be renamed back.

Depending on which taxonomy was used to identify species, different species codes may be used for species across EU member states. Check the [Reference Portal for Natura 2000](https://cdr.eionet.europa.eu/help/natura2000) (*Codelist for species (Annex II,IV,V)*) for species and their synonyms.

## <span id="example">EXAMPLE</span>

<div class="code">

    # list spatial layer(s) already availabe in the sqlite/spatialite database
    v.in.natura2000 -l input=Natura2000_end2014.sqlite

    # import already available spatial layer
    v.in.natura2000 input=Natura2000_end2014.sqlite existing_layer=sv1800

    # list biogeographic regions
    v.in.natura2000 -b input=Natura2000_end2014.sqlite

    # list EU member states codes
    v.in.natura2000 -m input=Natura2000_end2014.sqlite

    # list habitats of community interest
    v.in.natura2000 -h input=Natura2000_end2014.sqlite

    # list species of community interest
    v.in.natura2000 -s input=Natura2000_end2014.sqlite

    # list protected area site types
    v.in.natura2000 -t input=Natura2000_end2014.sqlite

    # import protected areas of type A
    v.in.natura2000 input=Natura2000_end2014.sqlite /
    output=pa_typeA sitetype=A

    # import protected areas with habitat 3230
    v.in.natura2000 input=Natura2000_end2014.sqlite /
    output=pa_habitat3230 habitat_code=3230

    # import protected areas with species 1800
    v.in.natura2000 input=Natura2000_end2014.sqlite /
    output=pa_species1800 species_code=1800

    # import protected areas within the Alpine biogeographical region
    v.in.natura2000 input=Natura2000_end2014.sqlite /
    output=pa_alpineregion biogeographic_region=Alpine

    # import protected areas of member state Austria
    v.in.natura2000 input=Natura2000_end2014.sqlite /
    output=pa_austria member_state=AT

     

</div>

## <span id="see-also">SEE ALSO</span>

*[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## <span id="author">AUTHOR</span>

Helmut Kudrnovsky

## SOURCE CODE

Available at: [v.in.natura2000 source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.natura2000) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.natura2000))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
