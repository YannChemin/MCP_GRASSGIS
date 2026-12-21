<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.import*** - Import and generation of patch raster data

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.pi.import**  

</div>

**r.pi.import --help**  

<div id="synopsis">

**r.pi.import** \[-**a**\] **input**=*string* **raster**=*name* **output**=*name* **keyval**=*integer* **id_col**=*integer* **val_col**=*integer* \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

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

**input**=*string* **\[required\]**  
Name of the input ASCII-file

**raster**=*name* **\[required\]**  
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**keyval**=*integer* **\[required\]**  
Category value of the patches

**id_col**=*integer* **\[required\]**  
Number of the column with patch IDs

**val_col**=*integer* **\[required\]**  
Number of the column with patch values

**title**=*"phrase"*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Import and generation of patch raster data based on individual patch based raster data.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset: In order to run *r.pi.import* we need an exported patch index raster:

<div class="code">

    r.pi.index input=landclass96 output=landclass96_forestclass5_area keyval=5 method=area

</div>

export this resulting map:

<div class="code">

    r.pi.export input=landclass96_forestclass5_area output=patch_area_out values=patch_area_values id_raster=forestclass5_ID stats=average,variance,min

</div>

modify it with R or just import the file again and assign the percentage coverage to each fragment. You need the *patch_area_values* file and the previously used input file *forestclass96* raster (important: the same patch coverage is mandatory otherwise patch ID in the text file and raster are not congruent!):

<div class="code">

    r.pi.import input=patch_area_values raster=landclass96 output=imported_values keyval=5 id_col=1 val_col=2

</div>

if you want to export the patch values to R and do e.g. a linear regression of two patch values and import them again in GRASS, do:  
apply r.pi.export with two indices (A and B), in `R`, do:

<div class="code">

    resid.AB <- resid(lm(A[,3]~B[,3])) #write residuals of a linear regression
    df.resid.AB <- data.frame(A[,1],resid.AB) #merge patch IDs and resid into same data frame
    write.table(df.resid.AB,"resid.for.GRASS",row.names=F,col.names=F)

</div>

exit R and run in GRASS:

<div class="code">

    r.pi.import input=resid.for.GRASS raster=landclass96 output=resid.AB keyval=5 id_col=1 val_col=2

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.export](r.pi.export.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.import source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.import) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.import))

Latest change: Thursday Mar 20 21:36:57 2025 in commit: 7286ecf7af235bfd089fb9b1b82fb383cf95f3fc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
