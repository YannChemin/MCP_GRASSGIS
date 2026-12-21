<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.silhouette.opencl*** - Finds objects of known silhouettes at any rotation in a foreground map, with a matched filter computed on an OpenCL device.

## KEYWORDS

[imagery](imagery.html), [object detection](topic_object_detection.html), [template matching](keywords.html#template%20matching), [mathematical morphology](keywords.html#mathematical%20morphology), [aircraft](keywords.html#aircraft), [OpenCL](keywords.html#OpenCL), [GPU](keywords.html#GPU)

## SYNOPSIS

<div id="name">

**i.silhouette.opencl**  

</div>

**i.silhouette.opencl --help**  

<div id="synopsis">

**i.silhouette.opencl** **input**=*name* \[**ring_input**=*name*\] **templates**=*name* \[**points**=*name*\] \[**footprint**=*name*\] \[**output**=*name*\] \[**template_output**=*name*\] \[**angle_output**=*name*\] \[**angle_step**=*float*\] \[**probability**=*float*\] \[**ring_gap**=*float*\] \[**ring_width**=*float*\] \[**min_input**=*float*\] \[**threshold**=*float*\] \[**overlap**=*float*\] \[**peak_radius**=*integer*\] \[**size_tiers**=*float*\[,*float*,...\]\] \[**strip_rows**=*integer*\] \[**device**=*string*\] \[**platform**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Foreground map (0-1, 1 = object), averaged inside the silhouette

**ring_input**=*name*  
Foreground map averaged in the ring around the silhouette (default: input)

**templates**=*name* **\[required\]**  
Templates file (see the manual)

**points**=*name*  
Detections: points with score, template and angle

**footprint**=*name*  
Footprints of the detections, valued by their category

**output**=*name*  
Best score of every evaluated cell

**template_output**=*name*  
Template of the best score (1, 2, ...)

**angle_output**=*name*  
Rotation of the best score (degrees counter-clockwise)

**angle_step**=*float*  
Rotation step (degrees)

Options: *0.1-180*

Default: *5*

**probability**=*float*  
Template probability from which a cell is inside the silhouette

Options: *0-1*

Default: *0.5*

**ring_gap**=*float*  
Distance between silhouette and ring (map units)

Default: *1*

**ring_width**=*float*  
Width of the ring (map units)

Default: *3*

**min_input**=*float*  
Silhouette centres are tried only where input is at least this

Default: *0.5*

**threshold**=*float*  
Minimum score of a detection

Default: *0.4*

**overlap**=*float*  
Largest share of a detection's footprint that better detections may already cover

Options: *0-1*

Default: *0.3*

**peak_radius**=*integer*  
Radius (cells) within which a detection centre is a score maximum

Default: *2*

**size_tiers**=*float\[,*float*,...\]*  
Area breakpoints (map units2) of template size tiers, searched from the largest down

**strip_rows**=*integer*  
Rows processed at once on the device

Default: *2048*

**device**=*string*  
OpenCL device type

Options: *auto, gpu, cpu*

Default: *auto*

**platform**=*string*  
Use only OpenCL platforms whose name contains this text

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#size-tiers" class="toc">Size tiers</a>
  - <a href="#templates-file" class="toc">Templates file</a>
  - <a href="#outputs" class="toc">Outputs</a>
  - <a href="#computation" class="toc">Computation</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.silhouette.opencl* finds objects of known silhouettes, at any rotation, in a foreground map. It was written to find aircraft in aerial images of storage areas from the shapes of aircraft already delineated there, but works for any object of fixed size and shape seen from above (vehicles, containers, ships).

The search is a matched filter, a soft form of the morphological hit-or-miss transform. Each template is rotated every **angle_step** degrees and resampled on the region grid. Its cells of probability at least **probability** form the *inside* of the silhouette, and the cells between **ring_gap** and **ring_gap** + **ring_width** map units around it form a *ring*. At every cell tried as a silhouette centre, the score is

``` text
score = mean(input over inside cells) - mean(ring_input over ring cells)
```

and the best score over all templates and rotations is kept, with the template and the rotation that gave it. The score is 1 for an object that fills the silhouette exactly on empty ground, and near 0 on uniform ground or inside a large object.

The **input** map is a foreground map: 1 on objects, 0 on the ground, in between where uncertain (for example a colour distance to the local ground, scaled to 0-1). An optional **ring_input** is used in the ring instead: shadows, which belong to the object but lie outside its silhouette, can be set to 0 there so that they do not lower the score. NULL cells count as 0 and are never tried as centres; so are cells where **input** is below **min_input**, which skips most of the ground and speeds up the search.

Detections are then picked among the cells that are the score maximum within **peak_radius** cells and reach **threshold**, from the best down. A candidate is kept when the footprints of the better detections already cover at most **overlap** of its own footprint.

### <span id="size-tiers">Size tiers</span>

By best score, a small template that fits a part of a large object snugly (a fuselage, a wing, an engine nacelle, a shadow) often outscores a large template that fits the whole object less tightly, so that large objects come out as their parts. With **size_tiers**, the templates are split by their mean inside area (map units squared) at the given breakpoints, and the tiers are searched one after the other from the largest templates down: in each tier, detections are picked as above, and the cells covered by the detections of the larger tiers are never tried as centres of a smaller silhouette (the **overlap** rule still applies to footprints that reach into them). With **size_tiers**=150,60, for example, templates of 150 map units squared and more are searched first, then those of 60 to 150, then the smaller ones. The score maps hold the best score over all tiers.

### <span id="templates-file">Templates file</span>

The **templates** file is plain text. Each template starts with a header line followed by its grid of probabilities (0-1), row by row, from north to south:

``` text
# Comment lines start with #.
template <name> <rows> <cols> <resolution>
<rows x cols values>
```

The template is centred on the centre of its grid, at ( - 1) / 2, ( - 1) / 2, and *resolution* is its cell size in map units: templates are resampled (bilinear) to the region resolution, so that the objects keep their real size. Names must not contain spaces. A template can be a single exemplar (0 and 1 values) or the mean of many aligned exemplars.

### <span id="outputs">Outputs</span>

- **points**: one point per detection at the silhouette centre, with the attributes *score*, *template* (name), *template_id* (1, 2, ...), *angle* (rotation of the template, degrees counter-clockwise from its orientation in the file), *azimuth* (direction of the template's column axis, degrees clockwise from north), *inside* and *ring* (the two means of the score).
- **footprint**: raster of the rotated silhouettes of the detections, valued by their category. *r.to.vect* turns it into areas that join the **points** table on *cat*.
- **output**, **template_output**, **angle_output**: best score, template and rotation at every cell tried.

### <span id="computation">Computation</span>

The sums over the inside and the ring are computed on row prefix sums, as two lookups per row run of the rotated silhouette, so that their cost grows with the height of the silhouette rather than with its area. The rows are processed in strips of **strip_rows** rows on the OpenCL device, one work item per candidate cell. The device is chosen as by *i.sam.opencl*: **device**=auto takes the first GPU and falls back to a CPU device (e.g. PoCL); **platform** restricts the search to platforms whose name contains a text.

The maps are held in memory: about 20 bytes per cell of the region.

## <span id="example">EXAMPLE</span>

Aircraft templates learnt from delineated aircraft, searched every 5 degrees in a foreground map at 1 m:

``` sh
g.region raster=foreground res=1
i.silhouette.opencl input=foreground ring_input=foreground_noshadow \
    templates=aircraft_templates.txt angle_step=5 threshold=0.45 \
    points=aircraft_found footprint=aircraft_footprint output=aircraft_score
r.to.vect input=aircraft_footprint output=aircraft_outlines type=area
```

The same, with large aircraft (templates of 150 m2 and more) searched before the small ones, so that the small templates do not take the parts of large aircraft:

``` sh
i.silhouette.opencl input=foreground ring_input=foreground_noshadow \
    templates=aircraft_templates.txt angle_step=5 threshold=0.45 \
    size_tiers=150 points=aircraft_found footprint=aircraft_footprint
```

## <span id="see-also">SEE ALSO</span>

*[i.sam.opencl](i.sam.opencl.md), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.silhouette.opencl source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.silhouette.opencl) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.silhouette.opencl))

Accessed: Wednesday Dec 02 18:27:28 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
