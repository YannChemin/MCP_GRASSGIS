<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.lidar.mcc*** - Reclassifies points of a LiDAR point cloud as ground / non-ground using a multiscale curvature based classification algorithm.

## KEYWORDS

[vector](vector.html), [lidar](topic_lidar.html), [classification](keywords.html#classification)

## SYNOPSIS

<div id="name">

**v.lidar.mcc**  

</div>

**v.lidar.mcc --help**  

<div id="synopsis">

**v.lidar.mcc** \[-**n**\] **input**=*name* **ground**=*name* **nonground**=*name* \[**nl**=*integer*\] \[**t**=*float*\] \[**j**=*float*\] \[**f**=*float*\] \[**s**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Filter negative outliers (default is positive)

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
Input point layer

Input vector point map

**ground**=*name* **\[required\]**  
Output ground return points

Output vector point map containing points classified as ground return

**nonground**=*name* **\[required\]**  
Output non-ground return points

Output vector point map containing points NOT classified as ground return

**nl**=*integer*  
Number of scale domains (nl)

nl

Default: *3*

**t**=*float*  
Curvature tolerance threshold (t)

Default: *0.3*

**j**=*float*  
Convergence threshold (j)

Default: *0.1*

**f**=*float*  
Tension parameter (f)

Default: *2*

**s**=*integer*  
Spline steps parameter (s)

Default: *10*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.lidar.mcc* is a modified implementation of the Multiscale Curvature Classification (MCC) algorithm proposed by Evans & Hudak 2007.

The aim of the MCC-procedure is to filter non-ground returns caused by vegetation cover from point clouds produced with any kind of LiDAR instrument (e.g. also instruments without intensity information).  

The basic principle of the algorithm is to classify those points as non-ground points which deviate more than a user-defined threshold (**t**) from a surface which was interpolated from the full point cloud as a thin plate (here implemented with a bilinear spline interpolation with Tykhonov regularization through *[v.outlier](https://grass.osgeo.org/grass-stable/manuals/v.outlier.html)*). Tension (**f**) and spline steps (**s**) parameter are passed to the relevant parameters in *[v.outlier](https://grass.osgeo.org/grass-stable/manuals/v.outlier.html)*.

On each scale domain *v.lidar.mcc* calls *[v.outlier](https://grass.osgeo.org/grass-stable/manuals/v.outlier.html)* repeatedly until the algorithm converges, i.e. less than the amount of points (percentage of input points to the iteration) defined in the convergence threshold (**j**) are classified as non-ground points. Scale domains are defined in relation to the current region. With a number of scale domains **(nl)** greater than 1 scale domains are distributed evenly "around" the current region. With the default number of three scale domains, the first scale domaine uses half the resolution of the current region, scale domain two uses the current region and scale domain three uses 1,5 times the resolution of the current region.

## <span id="notes">NOTES</span>

The optimal settings for the parameters of *v.lidar.mcc* depend very much on the resolution of the current region and the density of the LiDAR data, as well as terrain and vegetation. Therefore, a bit of try and error is usually required in order to find the optimal settings. In general spline steps (**s**) and curvature tolerance threshold (**t**) parameters have most influence on the results, where larger spline steps and a lower curvature tolerance threshold lead to more points clasified as non-ground points, but possibly also to increased clasification errors in complex terrain.

The algorithm by Evans & Hudak 2007 was developed for filtering LiDAR data in dense forest areas where not necessarily all pixels have a ground return point which is why a simple local minimum filering often is not sufficient.

In principle the algorithm works also on shrub-vegetation, however due to the lower vegetation type the curvature threshold will have to be lowered. In this case special attention should be payed to edges and peaks in the terrain which may be affected by low curvature tolerance thresholds. Therfore using a smaller cell size and wider spline steps is recommended for filtering lower structures like shrubs.

The effect and output of the filtering process can be visually inspected already during iterations when the resulting layer with non-ground points is displayed while the classification is running.  
However, especially the first runs on scale domains with a small pixels size can be relatively time consuming.

## <span id="examples">EXAMPLES</span>

Classifying ground points in a LIDAR point cloud:

<div class="code">

    # region settings (using an existing raster)
    g.region raster=elev_lid792_1m

    # import
    v.in.lidar -tr input=points.las output=points

    # classification
    v.lidar.mcc points ground=ground_points nonground=non_ground_points

</div>

![](v_lidar_mcc.png)

*Figure: Ground points (green) and non ground points (red)*

## <span id="see-also">SEE ALSO</span>

*[v.surf.bspline](https://grass.osgeo.org/grass-stable/manuals/v.surf.bspline.html), [v.outlier](https://grass.osgeo.org/grass-stable/manuals/v.outlier.html), [v.lidar.edgedetection](https://grass.osgeo.org/grass-stable/manuals/v.lidar.edgedetection.html)*

## <span id="references">REFERENCES</span>

Evans, J. S. & Hudak, A. T. 2007: A Multiscale Curvature Algorithm for Classifying Discrete Return LiDAR in Forested Environments. IEEE TRANSACTIONS ON GEOSCIENCE AND REMOTE SENSING 45(4): 1029 - 1038. <https://www.fs.usda.gov/rm/pubs_other/rmrs_2007_evans_j001.pdf>  
<https://sourceforge.net/p/mcclidar/wiki/Home/>

## <span id="author">AUTHOR</span>

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA), Oslo, Norway

## SOURCE CODE

Available at: [v.lidar.mcc source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.lidar.mcc) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.lidar.mcc))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
