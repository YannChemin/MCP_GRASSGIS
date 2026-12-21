<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.pov*** - Converts a raster map layer into a height-field file for POV-Ray.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**r.out.pov**  

</div>

**r.out.pov --help**  

<div id="synopsis">

**r.out.pov** **input**=*name* **output**=*name* \[**hftype**=*integer*\] \[**bias**=*float*\] \[**scale**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**output**=*name* **\[required\]**  
Name of output povray file (TGA height field file)

**hftype**=*integer*  
Height-field type (0=actual heights 1=normalized)

**bias**=*float*  
Elevation bias

**scale**=*float*  
Vertical scaling factor

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.pov* converts a user-specified raster map layer (map==name) into a height-field file for POVray (tga==name). The hftype==value option (where value is either 0 or 1) specifies the height-field type. When the user enters 0 the output will be actual heights. If entered 1 the cell-values will be normalized. If hftype is 0 (actual heights) the bias==value can be used to add or subtract a value from heights. Use scale==value to scale your heights by value. The GRASS program r.out.pov can be used to create height- field files for Persistence of Vision (POV) raytracer. POV can use a height-field defined in Targa (.TGA) image file format where the RGB pixel values are 24 bits (3 bytes). A 16 bit unsigned integer height-field value is assigned as follows: RED = high byte, GREEN = low byte, BLUE = empty.

## <span id="example">EXAMPLE</span>

An example Povray script file may look like this:

<div class="code">

    #include "shapes.inc"
    #include "colors.inc"
    #include "textures.inc"

    #declare Scale = 7;

    light_source { <40000, Scale*3000, 5000> color MainLight }

    camera {
       location < 23000, Scale*2000, 0>
       angle  90
       look_at < 23000, Scale*1400, 5000>
    }

    height_field  {
       tga "dem.lr.tga"
       smooth
       water_level 0.11  // 726 / 6553.6 = 0.111
        texture {
          pigment {
              image_map { // image is always projected from -z, with front facing  +z, top to +Y
                 ppm "map.lr.ppm"
                 once
              }
              rotate x*90 // align map to height_field
          }
        }
       finish {
              ambient 0.2         // Very dark shadows
              diffuse 0.8         // Whiten the whites
              phong 0.2           // shiny
              phong_size 100.0    // with tight highlights
              specular 0.5
              roughness 0.05
       }
       scale < 14500, Scale*6553.6, 13000 >
       translate <18300, 0, 1100>
    }

</div>

## <span id="author">AUTHOR</span>

Klaus D. Meyer, GEUM.tec GbR, eMail: *GEUM.tec@geum.de*

## SOURCE CODE

Available at: [r.out.pov source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.pov) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.pov))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
