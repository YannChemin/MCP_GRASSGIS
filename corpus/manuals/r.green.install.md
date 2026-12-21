<div class="toc">

#### Table of contents

- <a href="#name" class="toc">NAME</a>
- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#installation-on-microsoft-windows" class="toc">Installation on Microsoft Windows</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

<div id="container">

[![GRASS logo](grass_logo.png)](https://grass.osgeo.org/grass-stable/manuals/index.html)

------------------------------------------------------------------------

## <span id="name">NAME</span>

*r.green.install* - Toolset to check that all the necessary Python libraries like scipy and numexpr are present in the python path. The module also check post-installation troubles that sometimes may occur.

## <span id="keywords">KEYWORDS</span>

[raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), [biomass topic](https://grass.osgeo.org/grass-stable/manuals/topic_biomass.html)

## <span id="description">DESCRIPTION</span>

The module installs the missing Python libraries for different operating systems and provide a general menu in the GRASS GUI.

## <span id="notes">NOTES</span>

*r.green.install* checks that all the necessary Python libraries like scipy and numexpr are present in the python path. The module also check post-installation troubles that sometimes may occur.

### <span id="installation-on-microsoft-windows">Installation on Microsoft Windows</span>

You should install [GRASS GIS](https://grass.osgeo.org/download/windows/) with administrator rights; either the stand-alone installer or via OSGeo4W package, in a directory with full control of permissions, to be able to install the *r.green* modules.

![Microsoft Windows Permissions](r_green_install_permissions.png)  
Microsoft Windows Permissions

  
  
The *r.green* modules are based on Python libraries. The module *r.green.install -i* is able to download and install them. However, some troubles can raise due to new links or versions. In this case, you can manually download the following libraries in your GRASS installation directory from [https://www.lfd.uci.edu/~gohlke/pythonlibs/](https://web.archive.org/web/20231011171244/https://www.lfd.uci.edu/~gohlke/pythonlibs/) according with your GRASS download (32bit or 64bit):

| 32bit                                   | 64bit                                       |
|-----------------------------------------|---------------------------------------------|
| numpy-1.11.0b3+mkl-cp27-cp27m-win32.whl | numpy-1.11.0b3+mkl-cp27-cp27m-win_amd64.whl |
| scipy-0.17.0-cp27-none-win32.whl        | scipy-0.17.0-cp27-none-win_amd64.whl        |
| numexpr-2.5-cp27-cp27m-win32.whl        | numexpr-2.5-cp27-cp27m-win_amd64.whl        |

After the downloading, in the grass Command Console use the following code to install libraries and the *r.green* menu:

<div class="code">

    r.green.install -i

</div>

  
Check the list of suggested libraries with the previous table. If they agree, you can proceed with the installation. If you install the Energy menu, use the following command:

<div class="code">

    r.green.install -x

</div>

  
Close GRASS and restart the programm to have in the the menu the session energy with all the *r.green* modules.

## <span id="see-also">SEE ALSO</span>

*[r.green](r.green.html) - overview page*

## <span id="author">AUTHOR</span>

Pietro Zambelli (Eurac Research, Bolzano, Italy)

## SOURCE CODE

Available at: [r.green.install source code](https://github.com/OSGeo/grass-addons/tree/raster/r.green/r.green.install) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.green/r.green.install))

Latest change: Monday Jun 22 12:53:40 2026 in commit: 425b037ef1e9b0e72e14a0db5b7ba685ba4c21a4

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
