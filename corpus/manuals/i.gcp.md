<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.gcp*** - Manages Ground Control Points (GCPs) non-interactively.

## KEYWORDS

[imagery](imagery.html), [georectification](topic_georectification.html), [GCP](keywords.html#GCP)

## SYNOPSIS

<div id="name">

**i.gcp**  

</div>

**i.gcp --help**  

<div id="synopsis">

**i.gcp** \[-**lcduibrLB**\] **group**=*name* \[**image_coordinates**=*east,north*\] \[**target_coordinates**=*east,north*\] \[**status**=*string*\] \[**point**=*integer*\[,*integer*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List all ground control points

**-c**  
Clear all ground control points

**-d**  
Delete selected ground control points

**-u**  
Use selected ground control points

**-i**  
Ignore selected ground control points

**-b**  
Back up the point file

**-r**  
Restore the backup point file

**-L**  
List all ground control points in the backup point file

**-B**  
Remove the backup point file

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

**group**=*name* **\[required\]**  
Name of input imagery group

**image_coordinates**=*east,north*  
Image coordinates to add

**target_coordinates**=*east,north*  
Target coordinates to add

**status**=*string*  
Status for new ground control points

Options: *use, ignore*

Default: *use*

**point**=*integer\[,*integer*,...\]*  
Point number(s) to manage

Options: *1-*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.gcp* manages Ground Control Points (GCPs) non-interactively.

## <span id="notes">NOTES</span>

Unlike *g.gui.gcp*, *i.gcp* can be invoked from the command line or scripts to manage GCPs. It is recommended to create a backup copy of the original POINTS file using **-b** before making changes to the file. The backup POINTS file (POINTS_BAK) can be restored using **-r** or removed later using **-B**. GCPs in the backup POINTS file can be listed using **-L**.

## <span id="examples">EXAMPLES</span>

List all GCPs in group "sar":

<div class="code">

    i.gcp -l group=sar

</div>

Create a backup copy of the current POINTS file:

<div class="code">

    i.gcp -b group=sar

</div>

Clear all GCPs first by removing the POINTS file:

<div class="code">

    i.gcp -c group=sar

</div>

Add new GCPs at the bottom-left and top-right corners of the satellite imagery:

<div class="code">

    i.gcp group=sar image_coordinates=0,0,31996,32239 target_coordinates=493920,3880490,529470,3916310

</div>

Add another GCP that will be ignored for now and list all GCPs:

<div class="code">

    i.gcp -l group=sar image_coordinates=100,100 target_coordinates=500000,4000000 status=ignore

</div>

Use the GCP just added and list all:

<div class="code">

    i.gcp -u -l group=sar point=3

</div>

Delete point 1:

<div class="code">

    i.gcp -d -l group=sar point=1

</div>

Ignore points 1-2:

<div class="code">

    i.gcp -i -l group=sar point=1-2

</div>

List GCPs in the backup POINTS file:

<div class="code">

    i.gcp -L group=sar

</div>

Restore the backup POINTS file:

<div class="code">

    i.gcp -r group=sar

</div>

Remove the backup POINTS file:

<div class="code">

    i.gcp -B group=sar

</div>

## <span id="see-also">SEE ALSO</span>

The GRASS 4 *[Image Processing manual](https://grass.osgeo.org/gdp/imagery/grass4_image_processing.pdf)*

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html), [i.target](https://grass.osgeo.org/grass-stable/manuals/i.target.html), [i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html), [i.points.auto](i.points.auto.html), [Ground Control Points Manager](https://grass.osgeo.org/grass-stable/manuals/wxGUI.gcp.html)*

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com)

## SOURCE CODE

Available at: [i.gcp source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.gcp) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.gcp))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
