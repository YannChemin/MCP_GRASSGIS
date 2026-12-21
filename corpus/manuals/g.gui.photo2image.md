<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.photo2image*** - Corrects scanning distortions of a paper photo.

## KEYWORDS

[imagery](imagery.html), [GUI](topic_GUI.html), [aerial](keywords.html#aerial), [photo](keywords.html#photo), [georectification](keywords.html#georectification), [geometry](keywords.html#geometry), [GCP](keywords.html#GCP)

## SYNOPSIS

<div id="name">

**g.gui.photo2image**  

</div>

**g.gui.photo2image --help**  

<div id="synopsis">

**g.gui.photo2image** **group**=*name* **raster**=*name* **camera**=*string* **order**=*string* **extension**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**raster**=*name* **\[required\]**  
Name of input raster map

**camera**=*string* **\[required\]**  
The name of the camera (generated in i.ortho.camera)

The name of the camera (generated in i.ortho.camera)

**order**=*string* **\[required\]**  
The rectification order (no of Fiducial=4 -\> order=1, no of Fiducial=8 -\> order=2)

The rectification order (no of Fiducial=4 -\> order=1, no of Fiducial=8 -\> order=2)

Default: *1*

**extension**=*string* **\[required\]**  
The name of the output files extension (used in i.rectify)

The name of the output files extension (used in i.rectify)

Default: *\_ip2i_out*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#screenshot-of-g.gui.photo2image" class="toc">Screenshot of g.gui.photo2image</a>
- <a href="#for-a-detailed-operation-manual-please-read" class="toc">For a detailed operation manual please read</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

This module is based on **g.gui.gcp**, the GCP manager of GRASS. It is part of i.ortho.photo suite.

The aim of this module is to give absolute location values to the fiducial points present (in number of 4 or 8) in a *scanned* aerial photo.

This is necessary as (manual) scanning introduces distortions, rotations and also may not be limited to scan the boundary of the photo itself. It is thus necessary to give to each fiducial the exact coordinates in mm as given by the aerial photographic instrument design, which is unique per camera.

This module requires you to have made a group with your aerial photo **(i.group)**, a camera description file **(i.ortho.target)** and use them to launch the module. Additional requirements are the order of rectification (1 if no of Fiducials is 4, 2 if no of Fiducials is 8) and an extension file (if not given, defaults to \\filename_ip2i_out)

An example for project **imagery60**:

<div class="code">

    g.gui.photo2image group=aerial@PERMANENT raster=gs13.1@PERMANENT camera=gscamera order=2 extension=try --o

</div>

### <span id="screenshot-of-g.gui.photo2image">Screenshot of g.gui.photo2image</span>

<div align="center" style="margin: 10px">

[<img src="wxGUI_iphoto2image_frame.jpg" data-border="0" width="600" height="375" alt="Screenshot of g.gui.photo2image" />](wxGUI_iphoto2image_frame.jpg)  
*Figure: Screenshot of g.gui.photo2image*

</div>

## <span id="for-a-detailed-operation-manual-please-read">For a detailed operation manual please read</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

See also [video tutorials](https://grasswiki.osgeo.org/wiki/WxGUI/Video_tutorials#Georectifier) on GRASS Wiki.

## <span id="see-also">SEE ALSO</span>

*[i.ortho.photo](i.ortho.photo.html), [i.group](i.group.html), [i.ortho.camera](i.ortho.camera.html), [i.ortho.target](i.ortho.target.html), [i.rectify](i.rectify.html), [m.transform](m.transform.html), [v.rectify](v.rectify.html)*

## <span id="authors">AUTHORS</span>

Markus Metz  
  
*Based on the Georectifier (GRASS 6.4.0)* by Michael Barton  
Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [wxGUI GCP Manager for photo to image registration source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/photo2image) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/photo2image))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
