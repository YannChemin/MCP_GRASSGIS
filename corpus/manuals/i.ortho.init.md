<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ortho.init*** - Interactively creates or modifies entries in a camera initial exposure station file for imagery group referenced by a sub-block.

## KEYWORDS

[imagery](imagery.html), [orthorectify](topic_orthorectify.html)

## SYNOPSIS

<div id="name">

**i.ortho.init**  

</div>

**i.ortho.init --help**  

<div id="synopsis">

**i.ortho.init** \[-**rp**\] **group**=*name* \[**xc**=*float*\] \[**yc**=*float*\] \[**zc**=*float*\] \[**xc_sd**=*float*\] \[**yc_sd**=*float*\] \[**zc_sd**=*float*\] \[**omega**=*float*\] \[**phi**=*float*\] \[**kappa**=*float*\] \[**omega_sd**=*float*\] \[**phi_sd**=*float*\] \[**kappa_sd**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use initial values at run time

**-p**  
Print initial values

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

**xc**=*float*  
Initial Camera Exposure X-coordinate

**yc**=*float*  
Initial Camera Exposure Y-coordinate

**zc**=*float*  
Initial Camera Exposure Z-coordinate

**xc_sd**=*float*  
Apriori X-coordinate standard deviation

**yc_sd**=*float*  
Apriori Y-coordinate standard deviation

**zc_sd**=*float*  
Apriori Z-coordinate standard deviation

**omega**=*float*  
Initial Camera Omega (pitch) degrees

**phi**=*float*  
Initial Camera Phi (roll) degrees

**kappa**=*float*  
Initial Camera Kappa (yaw) degrees

**omega_sd**=*float*  
Apriori Omega (pitch) standard deviation

**phi_sd**=*float*  
Apriori Phi (roll) standard deviation

**kappa_sd**=*float*  
Apriori Kappa (yaw) standard deviation

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Aerial photographs may be either vertical or oblique. Vertical photographs can be truly vertical (nadir), or slightly tilted (less than 3 degree from the vertical). Usually aerial photos are tilted to some degree. We refer to the term *vertical photograph* up to a tilt of 3 degree.  
Oblique aerial photographs are purposely taken with an angle between 3 and 90 degree from the nadir direction.

**The use of *i.ortho.init* (menu 6) is only required when rectifying a tilted or oblique aerial photo.**

*i.ortho.init* creates or modifies entries in a camera initial exposure station file for imagery group referenced by a sub-block. These entries include: the (XC,YC,ZC) standard (e.g. UTM) approximate coordinates of the camera exposure station; initial roll, pitch, and yaw angles (in degrees) of the cameras attitude; and the *a priori* standard deviations for these parameters. During the imagery program, *i.ortho.rectify*, the initial camera exposure station file is used for computation of the ortho-rectification parameters. If no initial camera exposure station file exist, the default values are computed from the control points file created in *[g.gui.image2target](g.gui.image2target.html)*.

The following menu is displayed:

            Please provide the following information

        INITIAL XC: Meters                __________
        INITIAL YC: Meters                __________
        INITIAL ZC: Meters                __________
        INITIAL omega (pitch) degrees:    __________
        INITIAL phi  (roll) degrees:      __________
        INITIAL kappa  (yaw) degrees:     __________

        Standard Deviation XC: Meters     __________
        Standard Deviation YC: Meters     __________
        Standard Deviation ZC: Meters     __________
        Std. Dev. omega (pitch) degrees:  __________
        Std. Dev. phi  (roll) degrees:    __________
        Std. Dev. kappa  (yaw) degrees:   __________

            Use these values at run time? (1=yes, 0=no)

         AFTER COMPLETING ALL ANSWERS, HIT <ESC> TO CONTINUE
                      (OR <Ctrl-C> TO CANCEL)

The INITIAL values for (XC,YC,ZC) are expressed in standard (e.g. UTM) coordinates, and represent an approximation for the location of the camera at the time of exposure.

- X: East aircraft position;
- Y: North aircraft position;
- Z: Flight altitude above sea level

The INITIAL values for (omega,phi,kappa) are expressed in degrees, and represent an approximation for the cameras attitude at the time of exposure.

- Omega (pitch): Raising or lowering of the aircraft's front (turning around the wings' axis);
- Phi (roll): Raising or lowering of the wings (turning around the aircraft's axis);
- Kappa (yaw): Rotation needed to align the aerial photo to true north: needs to be denoted as +90 degree for clockwise turn and -90 degree for a counterclockwise turn.

If ground control points are available, the INITIAL values are iteratively corrected. This is particularl useful when the INITIAL values are rather rough estimates.

The standard deviations for (XC,YC,ZC) are expressed in meters, and are used as *a priori* values for the standard deviations used in computation of the ortho rectification parameters. Higher values improve the refinement of the initial camera exposure. As a rule of thumb, 5% of the estimated target extents should be used.

The standard deviations for (omega,phi,kappa) are expressed in degrees, and are used as *a priori* values for the standard deviations used in computation of the ortho rectification parameters. As a rule of thumb, 2 degrees should be used.

If *Use these values at run time? (1=yes, 0=no)* is set to 0, the values in this menu are not used.

## <span id="see-also">SEE ALSO</span>

*[i.ortho.photo](i.ortho.photo.html), [g.gui.photo2image](g.gui.photo2image.html), [g.gui.image2target](g.gui.image2target.html), [i.ortho.elev](i.ortho.elev.html), [i.ortho.camera](i.ortho.camera.html), [i.ortho.transform](i.ortho.transform.html), [i.ortho.rectify](i.ortho.rectify.html)*

## <span id="author">AUTHOR</span>

Mike Baba, DBA Systems, Inc.

## SOURCE CODE

Available at: [i.ortho.init source code](https://github.com/OSGeo/grass/tree/main/imagery/i.ortho.photo/i.ortho.init) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.ortho.photo/i.ortho.init))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
