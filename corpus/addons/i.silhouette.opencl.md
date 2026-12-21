# i.silhouette.opencl

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.silhouette.opencl`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Detections: points with score, template and angle

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| angle_step |  |  |  | 5 | Rotation step (degrees) |
| probability |  |  |  | 0.5 | Template probability from which a cell is inside the silhouette |
| ring_gap |  |  |  | 1 | Distance between silhouette and ring (map units) |
| ring_width |  |  |  | 3 | Width of the ring (map units) |
| min_input |  |  |  | 0.5 | Silhouette centres are tried only where input is at least this |
| threshold |  |  |  | 0.4 | Minimum score of a detection |
| overlap |  |  |  | 0.3 | Largest share of a detection's footprint that better detections  |
| peak_radius |  |  |  | 2 | Radius (cells) within which a detection centre is a score maximum |
| size_tiers |  |  |  |  | Area breakpoints (map units2) of template size tiers, searched  |
| strip_rows |  |  |  | 2048 | Rows processed at once on the device |
| device |  |  |  | auto | OpenCL device type |
| platform |  |  |  |  | Use only OpenCL platforms whose name contains this text |

## Source map

- `main.c`: `by_score@36`, `by_value_desc@43`, `main@154`
- `ocl_backend.c`: `ocl_errstr@26`, `ocl_check@70`, `contains_nocase@77`, `ocl_free@252`, `ocl_alloc@263`, `ocl_kernel@308`, `ocl_release@319`
- `templates.c`: `read_templates@22`, `sample@70`, `extent@87`, `chamfer@105`
- `tests/conftest.py`: `inside@27`, `_shape_expr@32`, `write_templates@42`, `session@57`, `templates@72`, `platform@77`, `angle_diff@81`, `dist@86`
- `tests/i_silhouette_opencl_test.py`: `run@11`, `detections@21`, `test_rejects_malformed_templates@32`, `test_rejects_short_template@41`, `test_finds_rotated_copies@49`, `test_footprint_matches_silhouette_area@68`, `test_score_map_low_on_ground_and_block@83`, `_part_templates@96`, `test_size_tiers_large_first@118`, `test_rejects_non_positive_tiers@139`

## Documentation found in the project

<!-- source: i.silhouette.opencl.html -->

## DESCRIPTION

*i.silhouette.opencl* finds objects of known silhouettes, at any rotation, in a foreground map. It was written to find aircraft in aerial images of storage areas from the shapes of aircraft already delineated there, but works for any object of fixed size and shape seen from above (vehicles, containers, ships).

The search is a matched filter, a soft form of the morphological hit-or-miss transform. Each template is rotated every **angle_step** degrees and resampled on the region grid. Its cells of probability at least **probability** form the *inside* of the silhouette, and the cells between **ring_gap** and **ring_gap** + **ring_width** map units around it form a *ring*. At every cell tried as a silhouette centre, the score is

``` text
score = mean(input over inside cells) - mean(ring_input over ring cells)
```

and the best score over all templates and rotations is kept, with the template and the rotation that gave it. The score is 1 for an object that fills the silhouette exactly on empty ground, and near 0 on uniform ground or inside a large object.

The **input** map is a foreground map: 1 on objects, 0 on the ground, in between where uncertain (for example a colour distance to the local ground, scaled to 0-1). An optional **ring_input** is used in the ring instead: shadows, which belong to the object but lie outside its silhouette, can be set to 0 there so that they do not lower the score. NULL cells count as 0 and are never tried as centres; so are cells where **input** is below **min_input**, which skips most of the ground and speeds up the search.

Detections are then picked among the cells that are the score maximum within **peak_radius** cells and reach **threshold**, from the best down. A candidate is kept when the footprints of the better detections already cover at most **overlap** of its own footprint.

### Size tiers

By best score, a small template that fits a part of a large object snugly (a fuselage, a wing, an engine nacelle, a shadow) often outscores a large template that fits the whole object less tightly, so that large objects come out as their parts. With **size_tiers**, the templates are split by their mean inside area (map units squared) at the given breakpoints, and the tiers are searched one after the other from the largest templates down: in each tier, detections are picked as above, and the cells covered by the detections of the larger tiers are never tried as centres of a smaller silhouette (the **overlap** rule still applies to footprints that reach into them). With **size_tiers**=150,60, for example, templates of 150 map units squared and more are searched first, then those of 60 to 150, then the smaller ones. The score maps hold the best score over all tiers.

### Templates file

The **templates** file is plain text. Each template starts with a header line followed by its grid of probabilities (0-1), row by row, from north to south:

``` text
# Comment lines start with #.
template <name> <rows> <cols> <resolution>
<rows x cols values>
```

The template is centred on the centre of its grid, at ( - 1) / 2, ( - 1) / 2, and *resolution* is its cell size in map units: templates are resampled (bilinear) to the region resolution, so that the objects keep their real size. Names must not contain spaces. A template can be a single exemplar (0 and 1 values) or the mean of many aligned exemplars.

### Outputs

- **points**: one point per detection at the silhouette centre, with the attributes *score*, *template* (name), *template_id* (1, 2, ...), *angle* (rotation of the template, degrees counter-clockwise from its orientation in the file), *azimuth* (direction of the template's column axis, degrees clockwise from north), *inside* and *ring* (the two means of the score).
- **footprint**: raster of the rotated silhouettes of the detections, valued by their category. *r.to.vect* turns it into areas that join the **points** table on *cat*.
- **output**, **template_output**, **angle_output**: best score, template and rotation at every cell tried.

### Computation

The sums over the inside and the ring are computed on row prefix sums, as two lookups per row run of the rotated silhouette, so that their cost grows with the height of the silhouette rather than with its area. The rows are processed in strips of **strip_rows** rows on the OpenCL device, one work item per candidate cell. The device is chosen as by *i.sam.opencl*: **device**=auto takes the first GPU and falls back to a CPU device (e.g. PoCL); **platform** restricts the search to platforms whose name contains a text.

The maps are held in memory: about 20 bytes per cell of the region.

## EXAMPLE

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

## SEE ALSO

*[i.sam.opencl](i.sam.opencl.md), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html)*

## AUTHORS

Yann Chemin

<!-- source: i.silhouette.opencl.md -->

## DESCRIPTION

*i.silhouette.opencl* finds objects of known silhouettes, at any
rotation, in a foreground map. It was written to find aircraft in
aerial images of storage areas from the shapes of aircraft already
delineated there, but works for any object of fixed size and shape seen
from above (vehicles, containers, ships).

The search is a matched filter, a soft form of the morphological
hit-or-miss transform. Each template is rotated every **angle_step**
degrees and resampled on the region grid. Its cells of probability at
least **probability** form the *inside* of the silhouette, and the cells
between **ring_gap** and **ring_gap** + **ring_width** map units around
it form a *ring*. At every cell tried as a silhouette centre, the score
is

```text
score = mean(input over inside cells) - mean(ring_input over ring cells)
```

and the best score over all templates and rotations is kept, with the
template and the rotation that gave it. The score is 1 for an object
that fills the silhouette exactly on empty ground, and near 0 on
uniform ground or inside a large object.

The **input** map is a foreground map: 1 on objects, 0 on the
ground, in between where uncertain (for example a colour distance to
the local ground, scaled to 0-1). An optional **ring_input** is used in
the ring instead: shadows, which belong to the object but lie outside
its silhouette, can be set to 0 there so that they do not lower the
score. NULL cells count as 0 and are never tried as centres; so are
cells where **input** is below **min_input**, which skips most of the
ground and speeds up the search.

Detections are then picked among the cells that are the score maximum
within **peak_radius** cells and reach **threshold**, from the best
down. A candidate is kept when the footprints of the better detections
already cover at most **overlap** of its own footprint.

### Size tiers

By best score, a small template that fits a part of a large object
snugly (a fuselage, a wing, an engine nacelle, a shadow) often outscores
a large template that fits the whole object less tightly, so that large
objects come out as their parts. With **size_tiers**, the templates are
split by their mean inside area (map units squared) at the given
breakpoints, and the tiers are searched one after the other from the
largest templates down: in each tier, detections are picked as above,
and the cells covered by the detections of the larger tiers are never
tried as centres of a smaller silhouette (the **overlap** rule still
applies to footprints that reach into them). With
**size_tiers**=150,60, for example, templates of 150 map units squared
and more are searched first, then those of 60 to 150, then the smaller
ones. The score maps hold the best score over all tiers.

### Templates file

The **templates** file is plain text. Each template starts with a
header line followed by its grid of probabilities (0-1), row by row,
from north to south:

```text
# Comment lines start with #.
template <name> <rows> <cols> <resolution>
<rows x cols values>
```

The template is centred on the centre of its grid, at
(<rows> - 1) / 2, (<cols> - 1) / 2, and *resolution* is its cell size
in map units: templates are resampled (bilinear) to the region
resolution, so that the objects keep their real size. Names must not
contain spaces. A template can be a single exemplar (0 and 1 values)
or the mean of many aligned exemplars.

### Outputs

- **points**: one point per detection at the silhouette centre, with
  the attributes *score*, *template* (name), *template_id* (1, 2, ...),
  *angle* (rotation of the template, degrees counter-clockwise from its
  orientation in the file), *azimuth* (direction of the template's
  column axis, degrees clockwise from north), *inside* and *ring*
  (the two means of the score).
- **footprint**: raster of the rotated silhouettes of the detections,
  valued by their category. *r.to.vect* turns it into areas that join
  the **points** table on *cat*.
- **output**, **template_output**, **angle_output**: best score, template
  and rotation at every cell tried.

### Computation

The sums over the inside and the ring are computed on row prefix sums,
as two lookups per row run of the rotated silhouette, so that their
cost grows with the height of the silhouette rather than with its area.
The rows are processed in strips of **strip_rows** rows on the OpenCL
device, one work item per candidate cell. The device is chosen as by
*i.sam.opencl*: **device**=auto takes the first GPU and falls back to a
CPU device (e.g. PoCL); **platform** restricts the search to platforms
whose name contains a text.

The maps are held in memory: about 20 bytes per cell of the region.

## EXAMPLE

Aircraft templates learnt from delineated aircraft, searched every
5 degrees in a foreground map at 1 m:

```sh
g.region raster=foreground res=1
i.silhouette.opencl input=foreground ring_input=foreground_noshadow \
    templates=aircraft_templates.txt angle_step=5 threshold=0.45 \
    points=aircraft_found footprint=aircraft_footprint output=aircraft_score
r.to.vect input=aircraft_footprint output=aircraft_outlines type=area
```

The same, with large aircraft (templates of 150 m2 and more) searched
before the small ones, so that the small templates do not take the parts
of large aircraft:

```sh
i.silhouette.opencl input=foreground ring_input=foreground_noshadow \
    templates=aircraft_templates.txt angle_step=5 threshold=0.45 \
    size_tiers=150 points=aircraft_found footprint=aircraft_footprint
```

## SEE ALSO

*[i.sam.opencl](i.sam.opencl.md),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html),
[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html)*

## AUTHORS

Yann Chemin

