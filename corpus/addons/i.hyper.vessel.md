# i.hyper.vessel

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.vessel`
> **Language**: make, python. Entry point: `i.hyper.vessel.py`.
> **Status**: local source; not necessarily published online.

Finds vessels in an imaging spectrometer cube and reconstructs their azimuth and speed by the strategy that suits the sensor (inter-band displacement, wake, hull axis).

## Interface (from parser directives / C definitions)

Flags:

- `-e` Print the strategy evaluation for the sensor and exit
- `-a` Add arrowheads to the motion vectors

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| source |  | no |  |  | Product file to import first with i.hyper.import (instead of input) |
| product | string |  |  | auto | Product type of source (and sensor of input when it has no metadata) |
| wavelengths | double | no | yes |  | Band centres in nm, bottom to top, for a cube without hyper.json |
| sensor | string |  |  | auto | Sensor of the cube (auto: from hyper.json); hyp4u1 reads every band at its own time |
| target | string |  |  | auto | Target size: compact (a few pixels, wake test) or hull (large vessel, silhouette displacement); auto picks hull below 10 m pixels |
| cloud |  | no |  |  | Cloud and cloud-shadow raster (non-zero is masked), for example from emit_cloud_ocl |
| lines |  | no |  |  | Motion vectors and hull axes as topologically cleaned polylines |
| spectra |  | no |  |  | Spectra of the vessel pixels with the drift of every band undone, at the position of each vessel at mid-acquisition (bands read in turn only) |
| strategy | string |  |  | auto | Motion strategy (auto: chosen from the sensor, see -e) |
| lags | double | no | yes |  | Acquisition time of each displacement band after the first, seconds (one per band in displace_bands) |
| displace_bands | double | no | yes |  | Band centres in nm used for the displacement (at least two, with lags) |
| wake_lifetime | double |  |  | 600 | Longest time a wake stays visible, seconds (speed lower bound = wake length / lifetime) |
| threshold | double |  |  | 0.03 | Excess reflectance in the SWIR over the local sea background for a detection |
| shadow_sigma | double |  |  | 1.7 | Cloud-shadow depth, in noise units, above which a target is rejected as cloud |
| min_speed | double |  |  | 1 | Minimum speed of a vessel under way, knots (displacement) |
| track_time | double |  |  | 600 | Duration drawn for a motion vector of known speed, seconds |
| track_length | double |  |  | 2000 | Length drawn for a motion vector of unknown speed, metres |

## Source map

- `i.hyper.vessel.py`: `evaluate@255`, `metres_per_pixel@303`, `dedup_ortho@342`, `detect@379`, `band_lags@595`, `local_background@611`, `detect_hulls@620`, `fit_positions@703`, `fit_track@728`, `displacement_hull@784`, `measure_hull@910`, `edge@942`, `register_hull@985`, `reconstruct_hull@1078`, `displacement@1159`, `cleanup@1186`, `read_meta@1198`, `write_spectra@1218`, `main@1257`
- `tests/hyp4u_vessel_test.py`: `materials@100`, `hull_raster@110`, `coarsen@142`, `render@148`, `scene_of@193`, `test_band_lags_of_hyp4u1@201`, `test_evaluation_of_hyp4u1@210`, `test_speed_and_heading_of_a_large_vessel@225`, `sam_deg@246`, `test_drift_free_spectra_of_the_hull@253`, `ds@281`, `test_module_on_the_hyp4u1_cube@290`
- `tests/i_hyper_vessel_test.py`: `sea@28`, `add_ship@35`, `scene@50`, `test_evaluation_per_sensor@54`, `test_displacement_exact@65`, `test_wake_gives_heading_and_stationary_does_not@81`, `ortho_copy@95`, `test_swath_edge_makes_no_wake@101`, `test_duplicated_ortho_cells_are_removed@113`, `test_dedup_leaves_a_plain_scene_alone@125`, `test_cloud_mask_rejects@131`, `ds@142`, `cube@151`, `run@174`, `test_module_writes_vectors@181`, `test_evaluation_flag@212`

## Documentation found in the project

<!-- source: i.hyper.vessel.html -->

## DESCRIPTION

*i.hyper.vessel* finds vessels in the open-ocean pixels of an imaging spectrometer cube and reconstructs their motion: an azimuth, and a speed where the data allow one. It reads every product that *i.hyper.import* imports (EMIT, EnMAP, PRISMA, Tanager and the native `ihyper` archive), either as a 3D raster already imported (**input**) or straight from the product file (**source** with **product**).

A motion vector is physics, not a fitting exercise: the module runs the strategy that the sensor supports, and says which one it ran (**-e** prints the evaluation for the cube and exits).

| Strategy       | Signal                                                                                                            | Gives                                                                                                                                                     | Needs                                                |
|----------------|-------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| *displacement* | A moving hull shifts between bands acquired at different times (the method of *i.vessel.velocity* for Sentinel-2) | Azimuth and speed, with a standard error                                                                                                                  | A time lag per band: **displace_bands** and **lags** |
| *wake*         | The trail behind the hull, tested against the same statistic on clean sea                                         | Azimuth (the hull heads away from the trail); a speed lower bound, the wake length over **wake_lifetime**; an upper bound from the hull length, sqrt(g L) | A wake of at least two pixels                        |
| *axis*         | The principal axis of the hull in metres                                                                          | Axis bearing with a 180 degree ambiguity                                                                                                                  | A hull of at least three pixels                      |

### Strategy per data source

| Source                         | Nominal pixel                      | Inter-band time lag                                                                                                                                                                                                          | Strategy run                                                                                          |
|--------------------------------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| EMIT                           | 60 m                               | None: every band of a frame is read at the same instant on one focal plane                                                                                                                                                   | *wake*, *axis*                                                                                        |
| EnMAP                          | 30 m                               | VNIR and SWIR are separate detectors; the SWIR sees the same ground about 86-88 ms after the VNIR (pre-launch papers, not in the product metadata): 0.4 m for a 10 kn vessel, so only hulls above about 60 kn are measurable | *wake*, *axis*; *displacement* when the VNIR and SWIR lags are given                                  |
| PRISMA                         | 30 m                               | VNIR and SWIR are separate detectors; no offset value found in the literature                                                                                                                                                | *wake*, *axis*; *displacement* when the lags are given                                                |
| Tanager                        | 30 m                               | One Dyson spectrometer and one focal plane; no inter-band lag documented                                                                                                                                                     | *wake*, *axis*                                                                                        |
| Hyp4U-1 (planned October 2027) | 4 m VNIR (to 1000 nm), 8 m SWIR    | 130 bands, 400-1700 nm, read in turn: band k is taken (k-1)/129 x 8.2 s after band 1, so every band has a known time; a 15 kn vessel moves 63 m                                                                              | *displacement* on silhouettes, with **sensor=hyp4u1** (the lags are computed, **lags** is not needed) |
| `ihyper` archive               | that of the sensor in its metadata | as the sensor                                                                                                                                                                                                                | as the sensor                                                                                         |

The module never assumes a lag: with **strategy=auto** the displacement runs only when **displace_bands** and **lags** are given. Sentinel-2 MSI is not a hyperspectral product; use *i.vessel.velocity* for it. The **strategy** option forces *wake*, *displacement* or *both*; with both, the displacement gives the azimuth and the wake confirms or contradicts its side (`confidence`).

### Large vessels (hull targets)

Below 10 m pixels (**target=auto**), or with **target=hull**, a vessel is several pixels long and is found in one SWIR band (1650 nm) as a region brighter than the local sea by **threshold** and by 5 noise units. Every hull material (paint, steel, wood, deck gear) is brighter than the sea there, while foam is darker than the sea: wakes and whitecaps, bright in the visible and NIR, drop out, and a hull is not merged with its wake. One band is used, so every part of the region was taken at the same instant. The region gives `length_m`, `width_m` and `axis_deg`; it must lie away from the swath edge and the **cloud** mask.

The velocity comes from the ends of the silhouette in the displacement bands (by default 700, 860, 1000, 1100, 1200, 1300, 1450, 1550 and 1650 nm for Hyp4U-1):

1.  In each band the silhouette is the saturated contrast with the sea (6 to 12 noise units); of its connected parts, the one with the most contrast for its distance to the detected region is the vessel, so whitecaps nearby do not count.
2.  Each end along the axis is placed where the mean contrast across the hull falls to half of its plateau. That point does not move when the hull is brighter in one band than in another (black steel goes from 0.05 at 750 nm to 0.37 at 1560 nm).
3.  The bow moves outwards, away from the other end. The other end is either the stern of a rigid hull, which moves inwards at the same speed, or the end of the wake, which stays where it was made and whose contrast changes with the band (foam is bright in the VNIR and dark in the SWIR). When the two ends agree, their precision-weighted mean is used; otherwise the bow alone. When no end moves outwards the vessel is stopped.
4.  Position against time is fitted by least squares, with one offset for the bands of another pixel size (the 8 m SWIR bands of Hyp4U-1). The worst positions are dropped while they are outliers. The standard error comes from the scatter.

For hulls of 40 m and longer, the hull is also registered in every band: the SWIR hull (without its wake) is the template, matched by normalised cross-correlation of the absolute contrast, with a sub-pixel peak. When that track is precise (below 1 m/s), it restricts the edge search to the predicted footprint plus 12 m, which cuts off another ship's wake crossing the bow. It replaces the edges when the edge fit fails (standard error above 1 m/s and twice that of the registration). Hulls below 40 m are two or three SWIR cells, too few for a template to beat a whitecap, so they are tracked by their edges alone. The wake test is not run on hulls.

The vessel point is the hull centre at mid-acquisition (`t_ref_s` after band 1: 4.1 s for Hyp4U-1).

### Drift-free hull spectra

With **spectra**, every vessel with a measured velocity gets its full spectrum, cell by cell, as it was at mid-acquisition. Band k shows the hull where it was at its own time t_k, displaced by v (t_k - t_ref); each band of a window around the vessel is moved back by that displacement (bilinear, sub-pixel), so that every band shows the hull at the same place. The hull cells of the realigned window are:

- the cells inside the SWIR-bright core (foam is darker than the sea in the SWIR, so no wake cell enters, and a dark deck is kept);
- on the edge of the core, the cells whose VNIR contrast with the sea is above 4 noise units and above 0.3 of that of their brightest neighbour, which keeps the 4 m detail and leaves out the halo of the point-spread function around a bright hull.

Holes are filled, and the connected part nearest the expected centre is kept. The **spectra** 3D raster has the levels of the input (one per band), the hull cells of all vessels at their mid-acquisition position and null elsewhere; its `hyper.json` holds the wavelengths and `reference_time_s`. The SWIR bands keep their 8 m resolution, resampled on the 4 m grid. A stopped vessel is copied without a shift. This needs a sensor whose bands are read in turn (**sensor=hyp4u1**).

On a simulated Hyp4U-1 scene (6 x 6 km, 23 vessels of 11 to 300 m, 0 to 35 kn, wakes proportional to speed), the module found all 23 vessels with one false detection. The speed error was 0.6 kn (mean absolute, bias +0.3 kn) and the azimuth error 2.1 degrees. On the 4242 fully covered hull cells, the median spectral angle to the truth (every band at mid-acquisition) was 2.3 degrees after the drift was undone, against 8.8 degrees in the cube as acquired (13 degrees for a 15 kn LNG carrier).

### Detection (compact targets)

The cube is read at the bands nearest 560, 860 and 1650 nm. In the SWIR the sea is dark, so a hull is a compact excess over the local median (**threshold**). A candidate is kept when:

1.  it is at least 12 pixels from the cells outside the swath (a step of reflectance at the swath boundary of an orthorectified cube reads as a wake; on the June EMIT cube it produced five false wakes of one common azimuth);
2.  it lies on open ocean: no reef, land or large cloud (structures of more than 14 pixels and a margin of 6 pixels around them);
3.  it is not in the **cloud** mask, if one is given (for example the class map of `emit_cloud_ocl --geometry=ortho`);
4.  it has at most 6 pixels and no other excess within 3 to 10 pixels, which rejects cumulus fields;
5.  it has no cloud shadow: the offset of the shadow is found as the dark spot in the mean stack of all targets, and a target with a spot deeper than **shadow_sigma** noise units at that offset is cloud.

The *wake* strategy compares, for 36 bearings, the mean high-pass NIR and SWIR signal in a three-pixel-wide strip 2 to 9 pixels away on one side of the hull with the other side. The maximum over bearings is tested against the same maximum at random clean-sea positions, so that the search over bearings does not create false wakes. The 99th percentile of that null is the threshold.

An orthorectified cube places the swath on the map grid by nearest neighbour, which copies some source pixels to the next cell (23 % of the cells of the EMIT June cube). A cell whose SWIR and NIR values equal those of a neighbour is a copy and is replaced by the local median before the tests, so that a copied hull cell is not read as a trail.

### Output

The **output** points hold all the vessel candidates, with `azimuth_deg` (null when undetermined), `speed_kn` and `speed_se_kn` (displacement), `speed_min_kn` and `speed_max_kn` (wake), `source` (`displacement`, `wake` or `none`), `status` (`moving`, `stationary` or `undetermined`), `confidence`, the hull measures (`npix`, `length_m`, `width_m`, `elong`, `axis_deg` for hulls of at least 3 pixels) and the detection quality (`peak_swir`, `shadow_sd`, `wake_stat`, `wake_sig`). For hull targets, `t_ref_s` is the time after band 1 of the point position, and `spec_npix` the number of cells written to **spectra**.

The **lines** map holds the motion vectors: a polyline from the vessel along its azimuth, of the length speed times **track_time** (or **track_length** when the speed is unknown); with **-a** also two arrowhead barbs. A vessel with a resolved hull axis but no azimuth gets a double-ended axis line, `kind=axis`. The lines are cleaned with *v.clean* (`snap`, `break`, `rmdupl`) and built with *v.build*: the tracks are broken where they cross, so that the nodes of the topology are the crossings, and the barbs join the shaft at a node.

A single EMIT pass at 60 m typically leaves most hulls without a significant wake, so the points have a null azimuth: that is the result, not a fault.

## NOTES

The module reads `hyper.json` of the cube for the sensor and the wavelengths. A cube without it needs **wavelengths** (and **product** for the sensor). The slices are read with *r3.cross.rast*, so the 3D raster is never converted level by level. The computational region is changed only inside the process.

Candidates are not confirmed vessels: an isolated small cumulus without a visible shadow passes the tests. Check against AIS or a second sensor.

## EXAMPLE

Evaluate the strategy for an EMIT cube, then find the vessels with the cloud classes of *emit_cloud_ocl*:

<div id="cb1" class="sourceCode">

``` sourceCode
i.hyper.vessel -e input=emit_scene
i.hyper.vessel input=emit_scene cloud=emit_scene_class_mask \
    output=vessels lines=vessel_tracks -a
```

</div>

EnMAP, with a VNIR-SWIR delay of 0.087 s (pre-launch papers) (550 nm and 1650 nm):

<div id="cb2" class="sourceCode">

``` sourceCode
i.hyper.vessel input=enmap_scene displace_bands=550,1650 lags=0.087 \
    output=vessels lines=vessel_tracks
```

</div>

Hyp4U-1 cube: speeds from the band timing, and the drift-free hull spectra:

<div id="cb3" class="sourceCode">

``` sourceCode
i.hyper.vessel input=hyp4u1_cube sensor=hyp4u1 output=vessels \
    lines=vessel_tracks spectra=vessel_spectra -a
```

</div>

## SEE ALSO

*[i.hyper.cloudremoval](i.hyper.cloudremoval.html), [i.hyper.import](i.hyper.import.html), [i.vessel.velocity](https://github.com/YannChemin/i.vessel.velocity), [r3.cross.rast](https://grass.osgeo.org/grass-stable/manuals/r3.cross.rast.html), [r3.to.rast](https://grass.osgeo.org/grass-stable/manuals/r3.to.rast.html), [v.build](https://grass.osgeo.org/grass-stable/manuals/v.build.html), [v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html)*

## AUTHORS

Yann Chemin

<!-- source: i.hyper.vessel.md -->

## DESCRIPTION

*i.hyper.vessel* finds vessels in the open-ocean pixels of an imaging
spectrometer cube and reconstructs their motion: an azimuth, and a speed
where the data allow one. It reads every product that *i.hyper.import*
imports (EMIT, EnMAP, PRISMA, Tanager and the native `ihyper` archive),
either as a 3D raster already imported (**input**) or straight from the
product file (**source** with **product**).

A motion vector is physics, not a fitting exercise: the module runs the
strategy that the sensor supports, and says which one it ran (**-e** prints
the evaluation for the cube and exits).

| Strategy | Signal | Gives | Needs |
|---|---|---|---|
| *displacement* | A moving hull shifts between bands acquired at different times (the method of *i.vessel.velocity* for Sentinel-2) | Azimuth and speed, with a standard error | A time lag per band: **displace_bands** and **lags** |
| *wake* | The trail behind the hull, tested against the same statistic on clean sea | Azimuth (the hull heads away from the trail); a speed lower bound, the wake length over **wake_lifetime**; an upper bound from the hull length, sqrt(g L) | A wake of at least two pixels |
| *axis* | The principal axis of the hull in metres | Axis bearing with a 180 degree ambiguity | A hull of at least three pixels |

### Strategy per data source

| Source | Nominal pixel | Inter-band time lag | Strategy run |
|---|---|---|---|
| EMIT | 60 m | None: every band of a frame is read at the same instant on one focal plane | *wake*, *axis* |
| EnMAP | 30 m | VNIR and SWIR are separate detectors; the SWIR sees the same ground about 86-88 ms after the VNIR (pre-launch papers, not in the product metadata): 0.4 m for a 10 kn vessel, so only hulls above about 60 kn are measurable | *wake*, *axis*; *displacement* when the VNIR and SWIR lags are given |
| PRISMA | 30 m | VNIR and SWIR are separate detectors; no offset value found in the literature | *wake*, *axis*; *displacement* when the lags are given |
| Tanager | 30 m | One Dyson spectrometer and one focal plane; no inter-band lag documented | *wake*, *axis* |
| Hyp4U-1 (planned October 2027) | 4 m VNIR (to 1000 nm), 8 m SWIR | 130 bands, 400-1700 nm, read in turn: band k is taken (k-1)/129 x 8.2 s after band 1, so every band has a known time; a 15 kn vessel moves 63 m | *displacement* on silhouettes, with **sensor=hyp4u1** (the lags are computed, **lags** is not needed) |
| `ihyper` archive | that of the sensor in its metadata | as the sensor | as the sensor |

The module never assumes a lag: with **strategy=auto** the displacement
runs only when **displace_bands** and **lags** are given. Sentinel-2 MSI is
not a hyperspectral product; use *i.vessel.velocity* for it. The
**strategy** option forces *wake*, *displacement* or *both*; with both, the
displacement gives the azimuth and the wake confirms or contradicts its side
(`confidence`).

### Large vessels (hull targets)

Below 10 m pixels (**target=auto**), or with **target=hull**, a vessel is
several pixels long and is found in one SWIR band (1650 nm) as a region
brighter than the local sea by **threshold** and by 5 noise units. Every hull
material (paint, steel, wood, deck gear) is brighter than the sea there, while
foam is darker than the sea: wakes and whitecaps, bright in the visible and
NIR, drop out, and a hull is not merged with its wake. One band is used, so
every part of the region was taken at the same instant. The region gives
`length_m`, `width_m` and `axis_deg`; it must lie away from the swath edge and
the **cloud** mask.

The velocity comes from the ends of the silhouette in the displacement bands
(by default 700, 860, 1000, 1100, 1200, 1300, 1450, 1550 and 1650 nm for
Hyp4U-1):

1. In each band the silhouette is the saturated contrast with the sea (6 to
   12 noise units); of its connected parts, the one with the most contrast
   for its distance to the detected region is the vessel, so whitecaps
   nearby do not count.
2. Each end along the axis is placed where the mean contrast across the
   hull falls to half of its plateau. That point does not move when the
   hull is brighter in one band than in another (black steel goes from 0.05
   at 750 nm to 0.37 at 1560 nm).
3. The bow moves outwards, away from the other end. The other end is either
   the stern of a rigid hull, which moves inwards at the same speed, or the
   end of the wake, which stays where it was made and whose contrast changes
   with the band (foam is bright in the VNIR and dark in the SWIR). When the
   two ends agree, their precision-weighted mean is used; otherwise the bow
   alone. When no end moves outwards the vessel is stopped.
4. Position against time is fitted by least squares, with one offset for
   the bands of another pixel size (the 8 m SWIR bands of Hyp4U-1). The
   worst positions are dropped while they are outliers. The standard error
   comes from the scatter.

For hulls of 40 m and longer, the hull is also registered in every band: the
SWIR hull (without its wake) is the template, matched by normalised
cross-correlation of the absolute contrast, with a sub-pixel peak. When that
track is precise (below 1 m/s), it restricts the edge search to the predicted
footprint plus 12 m, which cuts off another ship's wake crossing the bow. It
replaces the edges when the edge fit fails (standard error above 1 m/s and
twice that of the registration). Hulls below 40 m are two or three SWIR cells,
too few for a template to beat a whitecap, so they are tracked by their edges
alone. The wake test is not run on hulls.

The vessel point is the hull centre at mid-acquisition (`t_ref_s` after band
1: 4.1 s for Hyp4U-1).

### Drift-free hull spectra

With **spectra**, every vessel with a measured velocity gets its full
spectrum, cell by cell, as it was at mid-acquisition. Band k shows the hull
where it was at its own time t_k, displaced by v (t_k - t_ref); each band of a
window around the vessel is moved back by that displacement (bilinear,
sub-pixel), so that every band shows the hull at the same place. The hull cells
of the realigned window are:

- the cells inside the SWIR-bright core (foam is darker than the sea in the
  SWIR, so no wake cell enters, and a dark deck is kept);
- on the edge of the core, the cells whose VNIR contrast with the sea is above
  4 noise units and above 0.3 of that of their brightest neighbour, which
  keeps the 4 m detail and leaves out the halo of the point-spread function
  around a bright hull.

Holes are filled, and the connected part nearest the expected centre is kept.
The **spectra** 3D raster has the levels of the input (one per band), the hull
cells of all vessels at their mid-acquisition position and null elsewhere; its
`hyper.json` holds the wavelengths and `reference_time_s`. The SWIR bands keep
their 8 m resolution, resampled on the 4 m grid. A stopped vessel is copied
without a shift. This needs a sensor whose bands are read in turn
(**sensor=hyp4u1**).

On a simulated Hyp4U-1 scene (6 x 6 km, 23 vessels of 11 to 300 m, 0 to 35
kn, wakes proportional to speed), the module found all 23 vessels with one
false detection. The speed error was 0.6 kn (mean absolute, bias +0.3 kn) and
the azimuth error 2.1 degrees. On the 4242 fully covered hull cells, the median
spectral angle to the truth (every band at mid-acquisition) was 2.3 degrees
after the drift was undone, against 8.8 degrees in the cube as acquired (13
degrees for a 15 kn LNG carrier).

### Detection (compact targets)

The cube is read at the bands nearest 560, 860 and 1650 nm. In the SWIR the
sea is dark, so a hull is a compact excess over the local median
(**threshold**). A candidate is kept when:

1. it is at least 12 pixels from the cells outside the swath (a step of
   reflectance at the swath boundary of an orthorectified cube reads as a
   wake; on the June EMIT cube it produced five false wakes of one common
   azimuth);
2. it lies on open ocean: no reef, land or large cloud (structures of more
   than 14 pixels and a margin of 6 pixels around them);
3. it is not in the **cloud** mask, if one is given (for example the class
   map of `emit_cloud_ocl --geometry=ortho`);
4. it has at most 6 pixels and no other excess within 3 to 10 pixels, which
   rejects cumulus fields;
5. it has no cloud shadow: the offset of the shadow is found as the dark spot
   in the mean stack of all targets, and a target with a spot deeper than
   **shadow_sigma** noise units at that offset is cloud.

The *wake* strategy compares, for 36 bearings, the mean high-pass NIR and
SWIR signal in a three-pixel-wide strip 2 to 9 pixels away on one side of
the hull with the other side. The maximum over bearings is tested against
the same maximum at random clean-sea positions, so that the search over
bearings does not create false wakes. The 99th percentile of that null is
the threshold.

An orthorectified cube places the swath on the map grid by nearest neighbour,
which copies some source pixels to the next cell (23 % of the cells of the
EMIT June cube). A cell whose SWIR and NIR values equal those of a neighbour
is a copy and is replaced by the local median before the tests, so that a
copied hull cell is not read as a trail.

### Output

The **output** points hold all the vessel candidates, with `azimuth_deg`
(null when undetermined), `speed_kn` and `speed_se_kn` (displacement),
`speed_min_kn` and `speed_max_kn` (wake), `source` (`displacement`, `wake`
or `none`), `status` (`moving`, `stationary` or `undetermined`),
`confidence`, the hull measures (`npix`, `length_m`, `width_m`, `elong`,
`axis_deg` for hulls of at least 3 pixels) and the detection quality
(`peak_swir`, `shadow_sd`, `wake_stat`, `wake_sig`). For hull targets,
`t_ref_s` is the time after band 1 of the point position, and `spec_npix` the
number of cells written to **spectra**.

The **lines** map holds the motion vectors: a polyline from the vessel along
its azimuth, of the length speed times **track_time** (or **track_length**
when the speed is unknown); with **-a** also two arrowhead barbs. A vessel
with a resolved hull axis but no azimuth gets a double-ended axis line,
`kind=axis`. The lines are cleaned with *v.clean* (`snap`, `break`,
`rmdupl`) and built with *v.build*: the tracks are broken where they
cross, so that the nodes of the topology are the crossings, and the barbs
join the shaft at a node.

A single EMIT pass at 60 m typically leaves most hulls without a significant
wake, so the points have a null azimuth: that is the result, not a fault.

## NOTES

The module reads `hyper.json` of the cube for the sensor and the
wavelengths. A cube without it needs **wavelengths** (and **product** for the
sensor). The slices are read with *r3.cross.rast*, so the 3D raster is never
converted level by level. The computational region is changed only inside
the process.

Candidates are not confirmed vessels: an isolated small cumulus without a
visible shadow passes the tests. Check against AIS or a second sensor.

## EXAMPLE

Evaluate the strategy for an EMIT cube, then find the vessels with the cloud
classes of *emit_cloud_ocl*:

```sh
i.hyper.vessel -e input=emit_scene
i.hyper.vessel input=emit_scene cloud=emit_scene_class_mask \
    output=vessels lines=vessel_tracks -a
```

EnMAP, with a VNIR-SWIR delay of 0.087 s (pre-launch papers)
(550 nm and 1650 nm):

```sh
i.hyper.vessel input=enmap_scene displace_bands=550,1650 lags=0.087 \
    output=vessels lines=vessel_tracks
```

Hyp4U-1 cube: speeds from the band timing, and the drift-free hull spectra:

```sh
i.hyper.vessel input=hyp4u1_cube sensor=hyp4u1 output=vessels \
    lines=vessel_tracks spectra=vessel_spectra -a
```

## SEE ALSO

*[i.hyper.cloudremoval](i.hyper.cloudremoval.html),
[i.hyper.import](i.hyper.import.html),
[i.vessel.velocity](https://github.com/YannChemin/i.vessel.velocity),
[r3.cross.rast](https://grass.osgeo.org/grass-stable/manuals/r3.cross.rast.html),
[r3.to.rast](https://grass.osgeo.org/grass-stable/manuals/r3.to.rast.html),
[v.build](https://grass.osgeo.org/grass-stable/manuals/v.build.html),
[v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html)*

## AUTHORS

Yann Chemin

