<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.maxent.setup*** - Helper module to install Maxent to the addon directory

## KEYWORDS

[modeling](modeling.html), [Maxent](topic_Maxent.html)

## SYNOPSIS

<div id="name">

**r.maxent.setup**  

</div>

**r.maxent.setup --help**  

<div id="synopsis">

**r.maxent.setup** \[-**ju**\] \[**maxent**=*name*\] \[**java**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-j**  
Check if Java can be found on the system

Check if Java can be found from the GRASS GIS command line.

**-u**  
Overwrites maxent.jar in addon directory

If the Maxent executable already exists in the addon directory, it will be overwritten.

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

**maxent**=*name*  
Location Maxent jar file

Give the path to the Maxent executable file (maxent.jar)

**java**=*name*  
Location Jave executable

Give the path to the Java executable file.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#maxent" class="toc">Maxent</a>
  - <a href="#java" class="toc">Java</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.maxent.setup* addon provides a helper function to install Maxent and ensures that GRASS GIS can locate the Java executable, a prerequisite for running Maxent.

### <span id="maxent">Maxent</span>

The *r.maxent.train* and *r.maxent.predict* modules require the Maxent software, which can be downloaded from the [Maxent website](https://biodiversityinformatics.amnh.org/open_source/maxent). The *r.maxent.setup* installs this to the GRASS GIS addon directory. If you want to update the Maxent.jar file, use the **-u** flag.

### <span id="java">Java</span>

Maxent requires Java to be installed, and it should be accessible from the GRASS GIS environment. You can check this by running the *r.maxent.setup* with the **-j** flag.

On Windows, even if JAVA is installed and on the PATH, GRASS GIS may still not be able to find it. The reason is that OSGeo4W environment used by GRASS GIS on Windows has its own shell environment, which may not automatically inherit the system-wide PATH or environment variables from Windows. As a result, even if Java is correctly installed and accessible from a regular Command Prompt or PowerShell, it might not be visible to GRASS GIS within the OSGeo4W shell.

To enable GRASS GIS to find the path to the Java executable, you can set the path to the executable using the **java** parameter. The path will be written to a text file in the GRASS GIS addon directory, which can be used by the *r.maxent.train* and *r.maxent.predict* modules.

An arguably better but more involved way is to add the Java directory to the OSGeo4W PATH. See the NOTES for a short 'how to'.

## <span id="notes">NOTES</span>

Instead of using this addon to set the path to the java executable, you can add the Java directory to the OSGeo4W PATH temporarily. Open the Open the OSGeo4W shell and run the following:

<div class="code">

    set PATH=C:\Program Files\Java\jdk-XX.X.X\bin;%PATH%

</div>

Replace C:\Program Files\Java\jdk-XX.X.X\bin with your Java installation path. To make this change persistent, you need to edit the *osgeo4w.bat* file. This file can be found in the OSGeo4W installation folder. Locate the file, and find the line that starts with *set PATH=*.

At the end of that line, add a semi-colun and the path to the Java installation path. For example:

<div class="code">

    set PATH=%PATH%;C:\Program Files\Java\jdk-XX.X.X\bin;

</div>

Replace C:\Program Files\Java\jdk-XX.X.X\bin with your Java installation path. Save the file and restart the OSGeo4W shell. Note that you may need administrator rightrs to edit the osgeo4w.bat file.

## <span id="see-also">SEE ALSO</span>

- [v.maxent.train](v.maxent.train.html)
- [v.maxent.predict](v.maxent.predict.html)

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.maxent.setup source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.maxent.setup) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.maxent.setup))

Latest change: Thursday Oct 15 20:50:19 2026 in commit: 4b675a53fe37ccbd358ecb1dab6620f044bd3e9c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
