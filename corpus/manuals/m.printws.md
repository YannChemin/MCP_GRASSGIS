<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.printws*** - Opens a workspace file and creates a map sheet according to its visible contents.

## KEYWORDS

[misc](misc.html), [printing](topic_printing.html), [map](keywords.html#map), [layout](keywords.html#layout), [workspace](keywords.html#workspace)

## SYNOPSIS

<div id="name">

**m.printws**  

</div>

**m.printws --help**  

<div id="synopsis">

**m.printws** \[-**d**\] **input**=*name* \[**dpi**=*integer*\] **output**=*name* \[**page**=*string*\] \[**format**=*string*\] \[**maintitle**=*string*\] \[**font**=*string*\] \[**titlecolor**=*name*\] \[**maintitlesize**=*integer*\] \[**subtitle**=*string*\] \[**subtitlesize**=*integer*\] \[**psunderleft**=*string*\] \[**psunderright**=*string*\] \[**psundercentral**=*string*\] \[**pssize**=*integer*\] \[**region**=*name*\] \[**layunits**=*string*\] \[**pagemargin**=*string*\] \[**mapupperleft**=*string*\] \[**mapsize**=*string*\] \[**screendpi**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Debug - Leave temp files as is for alternative usage or checkup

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
Name of workspace file to process

**dpi**=*integer*  
DPI for the generated page

Default: *150*

**output**=*name* **\[required\]**  
Name of output file without extension

**page**=*string*  
Output map page size

Options: *A4landscape, A4portrait, LETTERlandscape, LETTERportrait, A3landscape, A3portrait, Flexi*

Default: *A4landscape*

**format**=*string*  
Output file format

Options: *pdf, png, tiff, bmp, ppm, jpg*

Default: *pdf*

**maintitle**=*string*  
Main title of map sheet

**font**=*string*  
Font for title above and postscript under the map

**titlecolor**=*name*  
Color

Title text color

Default: *black*

**maintitlesize**=*integer*  
Main title font size in layout units

**subtitle**=*string*  
Subtitle text above the map sheet in the middle

**subtitlesize**=*integer*  
Subtitle font size in layout units

**psunderleft**=*string*  
Postscript text under the map sheet on the left

**psunderright**=*string*  
Postscript text under the map sheet on the right

**psundercentral**=*string*  
Postscript text under the map sheet, centered

**pssize**=*integer*  
Postscript text font size in layout units

**region**=*name*  
Name of region to use - uses workspace displayed area if empty

**layunits**=*string*  
Unit used for layout specification

Options: *cm, mm, inch*

Default: *mm*

**pagemargin**=*string*  
Margins in layout units left,right,top,bottom

**mapupperleft**=*string*  
Map frame upper left coordinates - negative means centering

Default: *-1,-1*

**mapsize**=*string*  
Map frame size in layout units as width,height

Default: *1000*

**screendpi**=*integer*  
The DPI of your monitor

Default: *100*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#vector-legend-(d.legend.vect)-information" class="toc">Vector legend (d.legend.vect) information</a>
  - <a href="#multiple-display-support" class="toc">Multiple display support</a>
  - <a href="#windows-specific-settings-for-imagemagick" class="toc">Windows specific settings for ImageMagick</a>
- <a href="#tips-and-tricks" class="toc">Tips and tricks</a>
  - <a href="#title-macros" class="toc">Title macros</a>
  - <a href="#fill-your-map-display" class="toc">Fill your map display</a>
  - <a href="#making-illustrations-with-the-flexi-page-option" class="toc">Making illustrations with the Flexi page option</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*m.printws* adds a quick '**print w**ork**s**pace' function to GRASS GIS. Its purpose is to read a saved workspace file and render its content into a bitmap or PDF file similar to what the user configured in the workspace file for screen display, originally. As an opposite to other methods, the user is not required to create a separate map definition.

The module creates bitmap files so it is **not suitable to produce professional cartographic quality**. However, the following usage scenarios are recommended:

- Get a high resolution bitmap or PDF copy of a workspace composition to send in e-mail or include in office documents.
- Produce a quick printable page of the current screen composition.
- Use the main GRASS GIS window as a mapset composer. Supporting multiple displays whole mapset compositions could be saved as normal workspaces and printed in one run. Being a regular GRASS script it could be called from other scripts and command line as well. No GUI is necessary to be started since m.printws processes saved workspace files.
- Automatic redraw and regeneration of illustrations attached to a publication (See Flexi option).

## <span id="notes">NOTES</span>

The module is set up to run with a full set of default values. To get quick result it is enough to specify the workspace file as input and the name of the output file without its exentsion since it is added autmatically depending on the selected output format. It creates a PDF format A4 landscape page at 150 dpi as default. Margins are 25mm, map area is 1000mm. Map frame is centered between the margins.

When selecting font, font names visible to GRASS GIS are not self evident. To ease font selection an "\*" can be used to ask the script to look for a matching font. For example: *titlefont="Open\*"* should find OpenSans or similar variations.

While running, the module modifies the map area edges ratio according to the region edges ratio. It also reduces the map area to fit between margins. It means that even faulty settings are corrected automatically. **This is why initial settings of 1000mm map size and -1,-1 placement results an optimally filled and fitted page.**

When reducing the target dpi resolution the content gerenation is very fast. It is recommended to run tests around 100dpi or lower and once we are satisfied with the layout it is time to set the final target dpi.

The module tries to render everything what are checked on the layer list and also adds overlays like barscale, legend and north arrow**\***

<span class="small">***\*=As of August, 2016 overlay modules positioning is slightly different on a map display compared to the created maps in files. With manual aligment and saving the workspace again the required positions could be set manually.***</span>

  
Some **drawbacks** of the module which should be taken into consideration:

- Depending on the number of layers with opacity lower than 100% the number of temporarily generated files may increase. An A4 300 dpi page consumes ~33MB disk space and when joining the layers all these are read into memory or swapped to disk by ImageMagick. Using many transparent layers, higher page size or higher resolution may slows down processing. Please check you system monitor while the module runs to follow memory and disk consumption. **The default 150 dpi** is good for testing compositions meanwhile also saves disk space and processing time. 300 dpi or more is recommended for production printouts only.
- Font size of **label files** is not fitted yet to the dpi set by the user. Label files should be regenerated to lower or higher font size according to dpi size. Please consider that modern screens are around 100dpi or higher. If you render 300 dpi your labels should be drawn using 3 times bigger font size measured in dots.
- Some modules like d.wms (which can be added to displayed layers list in GUI to download, transform and display external WMS data source) download data again for each run. This is normal, however slower than rendering to a map display window. *The reason is that map display windows won't download again the data if you simply redraw the screen meanwhile m.printws cleans up after each run so there is no chance to create a cache mehcanism in the background.*

The module changes region meanwhile it runs but restores the original when finished.

### <span id="vector-legend-(d.legend.vect)-information">Vector legend (d.legend.vect) information</span>

The d.legend.vect module integrates well with the GRASS GIS Layer Manager. When the user exits the GUI, its settings and status became invalid. It means that d.legend.vect may face problems when restarting GRASS GIS and trying to use the saved workspace file with m.printws with its old settings. To prevent such issues do the following steps:

1.  Compose your vector legend using the GUI as it is provided by d.legend.vect.
2.  When you are staisfied with the result or preparing for printing with m.printws, set an output CSV file in the d.legend.vect dialog. This could be done on the In/Out tab.
3.  Click the OK button.
4.  In the background, your composed legend contents will be listed to the corresponding CSV file.
5.  Reopen the d.legend.vect dialog.
6.  On the In/Out tab cut the text from the "Output csv file:" field and paste it to the "Input legend file:"
7.  Clik OK and check if you legend is still the same as you want it to be.
8.  Save the workspace as usual.

Thusly prepared vector legends will be printed correctly by m.printws. If you would like to modify your legend, delete the "Input legend file:" field on the In/Out tab and also repeat the process above before printing.

### <span id="multiple-display-support">Multiple display support</span>

When your workspace contains more than one display definitions m.printws would create multiple maps printing all displays on a separate page in a separate file. File naming is automatic and works like demonstrated blow if having to displays named 'Downtown' and 'OVERVIEW OF CITY':

- File name entered for output: /path/to/file/outname.pdf
- Generated map 1: /path/to/file/outname_DISPLAY_1_Downtown.pdf
- Generated map 2: /path/to/file/outname_DISPLAY_2_OVERVIEW OF CITY.pdf

When regenerating the map the files are overwritten. Selecting a full name as output (outname_DISPLAY_2_Downtown.pdf) the module will recognize its own additinons \_DISPLAY_2\_.... and .pdf and won't duplicate them in the newly generated filenames.

### <span id="windows-specific-settings-for-imagemagick">Windows specific settings for ImageMagick</span>

ImageMagick (IM) is essential for merging createt map layers and convert to the desired format. On Windows, IM should be installed by the user and be sure to add IM program directory to the PATH. It is done by the IM installation program on windows. However, for GRASS GIS, the OSGeo4W environment should be changed. Find the *o4w_env.bat* file in the OSGeo4W installation path. This is usually under C:\OSGeo4W\bin. Look at this part:

<div class="code">

    REM start with clean path
    set Path=%OSGEO4W_ROOT%\bin;%WINDIR%\system32;%WINDIR%;%WINDIR%\WBem

</div>

and put back Windows path or if there is a collision in your system, add only IM path at the beginning (add %Path%; before the first occurence of %WINDIR%).

<div class="code">

    REM start with clean path
    set Path=%OSGEO4W_ROOT%\bin;%Path%;%WINDIR%\system32;%WINDIR%;%WINDIR%\WBem

</div>

Save the .bat file. Restart GRASS GIS after this change. To check whether IM is accessible, in the GRASS GIS Layer Manager window click on *the Command console* tab and enter:

<div class="code">

    magick convert

</div>

If everything went fine, you will see the IM convert command help.

## <span id="tips-and-tricks">Tips and tricks</span>

### <span id="title-macros">Title macros</span>

There is a macro possibility for titles.

- \$DISPLAY - as it is in the **title** field by default - in any of the text fields the name of the corresponting display will be used for text.
- \$USERNAME - for user login name
- \$TIME24 - 15:25:33
- \$DATEYMD - 2016.08.02
- \$DATEMDY - 08/02/2016
- \$GXW - name of the workspace file printed (full path)

Please take care of possible command line variable expansion rules of your own operating system or shell. For example on Linux or generally in Bash **\$** sign is used for shell variables. So, when calling m.printws from command line take care to use single quotes around such parameter values like this to prevent substitution:

<div class="code">

    ... maintitle='$DISPLAY' ...

</div>

### <span id="fill-your-map-display">Fill your map display</span>

By filling the map display of GRASS GIS positioning of map gadgets like legends, scale and north arrow could be more consequent. A fully drawn map window is also a space saver on paper hardcopies.

<img src="m.printws_fullwindow.png" height="100" alt="Filled map display" /> <img src="m.printws_smallerwindow.png" height="100" alt="Partly filled map display" />  
*Figure: Demonstration of filled or partly filled map displays*

  
On the figures above the difference is clearly visible. Before running m.printws it is recommended to fill the map display fully with map content. It could be easily done with the *Pan* tool.

<img src="m.printws_pan.png" height="100" alt="Pan function" />   <img src="m.printws_filledagainwindow.png" height="100" alt="Partly filled map display" />  
*Figure: Using Pan function display could be filled again*

  
Using the tool and making a minor movement or a simple click the map will fill the display again. After this alignment with the *Pan* tool the workspace must be saved again so m.printws could print up to the newly set extents.

### <span id="making-illustrations-with-the-flexi-page-option">Making illustrations with the *Flexi* page option</span>

When creating figures for scientific articles or book illustration purposes maps usually don't have elements like titles and others outside the map frame. In research papers map content is described in subtitles as *Figure nn.:* and so on. In this case page options like A4, or A4 landscape would always have white stripes on the top/bottom or left/right even when margin is set to be zero. This is because the ratio of the edges of the map never exactly follows the ratio of the A4 or other page edges. Supporting the creation of publication ready images (especially when the target format is tif, png or jpg) the **Flexi option is introduced** as a virtual page size. Using the Flexi page:

- Titles and other external elements won't be generated even if they would be defined.
- Page content will be reduced to the map area only.
- There will be no margin independently of the ratio of the map edges.
- No postprocess is necessary (for example: cutting to size in photoshop ). Illustration redraw can be fully automatic in case of content change by repeating the m.printws run

  
  
<span class="small">***Background:** The Flexi mechanism actually sets up the same layout as it is specified with margins and titles on a 300x300mm page and then cuts off everything outside the map frame together with cancelling the rendering of title elements.*</span>  
  
An ideal resolution could easily be set using the dpi option of m.printws.

## <span id="example">EXAMPLE</span>

<div class="code">

    # create am A4 landscape 150dpi PDF copy of a workspace
    m.printws input=/home/kuszi/grassdata/Duna/maps/VP/nice_vectors_workspace.gxw \
    output=/home/kuszi/grassdata/Duna/maps/VP/sample_generated_printws maintitle=MAIN \
    subtitle=sub psunderleft=left psunderright=right psundercentral=center \
    region=cartosim_2@PERMANENT pagemargin=10

</div>

<img src="m.printws_screen.png" width="400" alt="Screen view of workspace" />  
*Figure: Screen view of workspace*

  

<img src="m.printws_sample_print.png" width="400" alt="m.printws run example" />  
*Figure: m.printws run example created from the same workspace*

## <span id="see-also">SEE ALSO</span>

*[d.legend.vect](https://grass.osgeo.org/grass-stable/manuals/d.legend.vect.html), [g.gui](https://grass.osgeo.org/grass-stable/manuals/g.gui.html), [ps.map](https://grass.osgeo.org/grass-stable/manuals/ps.map.html) is an alternative option, [d.labels](https://grass.osgeo.org/grass-stable/manuals/d.labels.html), [ImageMagick](https://imagemagick.org)*

[GRASS environment variables for rendering](https://grass.osgeo.org/grass-stable/manuals/variables.html#list-of-selected-grass-environment-variables-for-rendering) (GRASS_RENDER_FRAME)

## <span id="author">AUTHOR</span>

Robert Kuszinger, Giscom Kkt Hungary

Based on *d.\** commands and their functions in GRASS 7 by many authors.  
Depends on *ImageMagick* multi-platform image manipulation tools.  

## SOURCE CODE

Available at: [m.printws source code](https://github.com/OSGeo/grass-addons/tree/src/misc/m.printws) ([history](https://github.com/OSGeo/grass-addons/commits/src/misc/m.printws))

Latest change: Friday Feb 27 14:40:02 2026 in commit: 1de1d5fe860cd77fea7826131f2a0d53da30426f

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
