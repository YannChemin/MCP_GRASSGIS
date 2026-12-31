# v.gsflow.segments

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.gsflow.segments`
> **Language**: make, python. Entry point: `v.gsflow.segments.py`.
> **Status**: local source; not necessarily published online.

Prepares stream segments for PRMS and GSFLOW

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Vector stream network from r.stream.extract |
| output |  | yes |  |  | Segments: stream segments for GSFLOW / PRMS |
| icalc | integer | no |  | 1 | Stream depth option: 0-const; 1,2-Manning (rect/8-pt); 3-aQ^b |
| cdpth | double | no |  | 0.4 | Flow depth coefficient [meters]; used if ICALC=3 |
| fdpth | double | no |  | 0.42 | Flow depth exponent; used if ICALC=3 |
| awdth | double | no |  | 4 | Flow width coefficient [meters]; used if ICALC=3 |
| bwdth | double | no |  | 0.23 | Flow width exponent; used if ICALC=3 |
| iupseg | string | no |  | 0,0 | Category of upstream diversion segment (from_cat,to_cat,...) |
| flow | string | no |  | 0,0 | Streamflow entering the upstream-most segs (cat,Q,cat,Q,...) |
| runoff | string | no |  | 0,0 | Diffuse runoff entering each segment (cat,Q,cat,Q,...) |
| etsw | string | no |  | 0,0 | Direct removal of in-channel water by ET (cat,Q,cat,Q) |
| pptsw | string | no |  | 0,0 | Direct precipitation on the stream (cat,Q,cat,Q) |
| roughch_value | double | no |  | 0.035 | In-channel Manning's n (single value) for ICALC=1,2 |
| roughch_raster | string | no |  |  | In-channel Manning's n raster map for ICALC=1,2 |
| roughch_points | string | no |  |  | In-channel Manning's n vector point meas for ICALC=1,2 |
| roughch_pt_col | string | no |  |  | Column name for in-channel n point measurements |
| roughbk_value | double | no |  | 0.06 | Overbank Manning's n for ICALC=2 |
| roughbk_raster | string | no |  |  | Overbank Manning's n raster map for ICALC=2 |
| roughbk_points | string | no |  |  | Overbank Manning's n vector point meas for ICALC=2 |
| roughbk_pt_col | string | no |  |  | Column name for overbank n point measurements |
| width1 | double | no |  | 5 | Upstream width in segment [m], uniform in watershed |
| width2 | double | no |  | 5 | Downstream width in segment [m], uniform in watershed |
| width_points | string | no |  |  | Channel width point meas vect (instead of width1,width2) |
| width_points_col | string | no |  |  | Channel width point meas vect column |
| width1 | double | no |  | 5 | Upstream width in segment [m], uniform in watershed |
| width2 | double | no |  | 5 | Downstream width in segment [m], uniform in watershed |
| width_points | string | no |  |  | Channel width point meas vect (instead of width1,width2) |
| width_points_col | string | no |  |  | Channel width point meas vect column |
| fp_width_value | double | no |  | 0 | Floodplain width as constant value (ICALC=2) |
| fp_width_pts | string | no |  |  | Floodplain width measurement vector (ICALC=2) |
| fp_width_pts_col | string | no |  |  | Floodplain width measurement column (ICALC=2) |

## Source map

- `v.gsflow.segments.py`: `main@294`

## Documentation found in the project

<!-- source: v.gsflow.segments.html -->

## DESCRIPTION

*v.gsflow.segments* produces channel segments that are each one link in the full drainage network. Each segment also corresponds to a hydrologic response unit (HRU) in this formulation. These are used for the USGS combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S. Liess, and L. Sabeeri (2016), Modeling the role of groundwater and vegetation in the hydrological response of tropical glaciated watersheds to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export.html), [v.gsflow.gravres](v.gsflow.gravres.html), [v.gsflow.grid](v.gsflow.grid.html), [v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.mapdata](v.gsflow.mapdata.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)

## AUTHOR

Andrew D. Wickert

<!-- source: v.gsflow.segments.md -->

## DESCRIPTION

*v.gsflow.segments* produces channel segments that are each one link in
the full drainage network. Each segment also corresponds to a hydrologic
response unit (HRU) in this formulation. These are used for the USGS
combined groundwater (MODFLOW) and surface-water (PRMS) model GSFLOW.

## REFERENCES

Ng, G.-H. C., A. D. Wickert, R. L. McLaughlin, J. La Frenierre, S.
Liess, and L. Sabeeri (2016), Modeling the role of groundwater and
vegetation in the hydrological response of tropical glaciated watersheds
to climate change, in AGU Fall Meeting Abstracts, H13L–1590, San
Francisco, CA.

## SEE ALSO

[v.gsflow.export](v.gsflow.export.md),
[v.gsflow.gravres](v.gsflow.gravres.md),
[v.gsflow.grid](v.gsflow.grid.md),
[v.gsflow.hruparams](v.gsflow.hruparams.md),
[v.gsflow.reaches](v.gsflow.reaches.md),
[v.gsflow.mapdata](v.gsflow.mapdata.md),
[v.stream.inbasin](v.stream.inbasin.md),
[v.stream.network](v.stream.network.md)

## AUTHOR

Andrew D. Wickert

