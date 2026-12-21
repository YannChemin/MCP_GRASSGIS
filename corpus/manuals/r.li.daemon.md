<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## Support for landscape index calculations on raster

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

This documentation is focused on scientists and developers who wants to implement a new landscape index computation. Refer to the [r.li](r.li.html) modules overview and [g.gui.rlisetup](g.gui.rlisetup.html) module for user-focused documentation.

*r.li.daemon* provides support for landscape index calculations on raster maps. It hides the management of areas, defined using [g.gui.rlisetup](g.gui.rlisetup.html) command. It is not used like a standalone program, but its functions are a library used by all *r.li.\[index\]* commands.  
This description is a tutorial for new index definition.  
  
The developer has only to focus on a unique area, like in mathematical definitions, and has to write a C implementation of it.  
The areas are defined using a *struct* called **area_des** and it members are explained in the source code (doxygen) documentation.

To write a new index only two steps are needed:

1.  Define a function and insert its declaration on file **index.h** in *r.li.daemon* folder, which contains all index declarations. This function must be of this kind:
    <div class="code">

                int index(int fd, char ** par, area_des ad, double * result)
            

    </div>

    where:
    - *fd* is the raster map descriptor
    - *par* is a matrix for special parameter (like argv in main)
    - *ad* is the area descriptor
    - *result* is where to put the index calculation result

    This function has to return 1 on success and 0 otherwise. This function type is defined using typedef named `rli_func`.
2.  Create a main for command line arguments parsing, and call the function
    <div class="code">

                int calculateIndex(char *file, rli_func *f,
                                   char **parameters, char *raster, char *output);
            

    </div>

    from the *r.li* library, for starting raster analysis.  
    It follows the meaning of parameters:
    - *file* name of configuration file created using [g.gui.rlisetup](g.gui.rlisetup.html)
    - *f* pointer to index function defined above
    - *parameters* pointer to index special parameters
    - *raster* name of raster to use
    - *output* output file name

Compile it using a changed Makefile based on the file for *r.li.patchdensity*.

Refer to the *r.li* library documentation in the source code and implementation of *r.li* modules for details and examples.

## <span id="notes">NOTES</span>

Using GRASS library function to access raster rows can slow down moving windows execution. It is recommended to use  

<div class="code">

    RLI_get_cell_row(int, int, area_des)
    RLI_get_fcell_row(int, int, area_des)
    RLI_get_dcell_row(int, int, area_des)

</div>

  
to use an ad hoc build memory management developed to speed up the system. The documentation is in doxygen files.

## <span id="see-also">SEE ALSO</span>

*[old r.le manual](https://grass.osgeo.org/gdp/landscape/r_le_manual5.pdf)*  
*[r.li](r.li.html)* - package overview  
*[g.gui.rlisetup](g.gui.rlisetup.html)*

## <span id="references">REFERENCES</span>

McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. ([PDF](https://doi.org/10.2737/PNW-GTR-351))

## <span id="authors">AUTHORS</span>

Claudio Porta and Lucio Davide Spano, students of Computer Science University of Pisa (Italy).  
Commission from Faunalia Pontedera (PI)  
Rewritten from "r.le.setup" by William L. Baker  
Various bug fixes by Markus Metz

## SOURCE CODE

Available at: [Support for landscape index calculations on raster source code](https://github.com/OSGeo/grass/tree/main/raster/r.li/r.li.daemon) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.li/r.li.daemon))

Latest change: Friday Apr 17 01:04:26 2026 in commit: 5a31d549cc0150239894bd2b9e67250af87d38b5

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
