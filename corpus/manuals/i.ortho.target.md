<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ortho.target*** - Select or modify the imagery group target.

## KEYWORDS

[imagery](imagery.html), [orthorectify](topic_orthorectify.html)

## SYNOPSIS

<div id="name">

**i.ortho.target**  

</div>

**i.ortho.target --help**  

<div id="synopsis">

**i.ortho.target** **group**=*name* **target_project**=*name* **target_mapset**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of imagery group for ortho-rectification

**target_project**=*name* **\[required\]**  
Project (location) name

Name of target project (location) for ortho-rectification

**target_mapset**=*name* **\[required\]**  
Name of mapset (default: current search path)

Name of target mapset for ortho-rectification

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ortho.target* sets the image group target project (location) and mapset.

## <span id="see-also">SEE ALSO</span>

*[i.ortho.photo](i.ortho.photo.html), [i.ortho.elev](i.ortho.elev.html), [i.ortho.camera](i.ortho.camera.html), [g.gui.photo2image](g.gui.photo2image.html), [g.gui.image2target](g.gui.image2target.html), [i.ortho.init](i.ortho.init.html), [i.ortho.rectify](i.ortho.rectify.html)*

## <span id="author">AUTHOR</span>

Mike Baba, DBA Systems, Inc.  
GRASS development team, 2017

## SOURCE CODE

Available at: [i.ortho.target source code](https://github.com/OSGeo/grass/tree/main/imagery/i.ortho.photo/i.ortho.target) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.ortho.photo/i.ortho.target))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
