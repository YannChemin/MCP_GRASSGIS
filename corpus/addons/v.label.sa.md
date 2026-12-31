# v.label.sa

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.label.sa`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Create optimally placed labels for vector map(s)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| column |  |  |  |  | Name of attribute column to be used for labels |
| labels |  |  |  |  | Name for new paint-label file |
| font |  |  |  |  | Name of TrueType font (as listed in the fontcap) |
| size |  |  |  | 100 | Label size (in map-units) |
| isize |  |  |  | 10 | Icon size of point features (in map-units) |
| charset |  |  |  |  | Character encoding (default:  |
| color |  |  |  | black | Text color |
| hcolor |  |  |  | none | Highlight color for text |
| hwidth |  |  |  | 0 | Width of highlight coloring |
| background |  |  |  | none | Background color |
| opaque |  |  |  | yes | Opaque to vector (only relevant if background color is selected) |
| border |  |  |  | none | Border color |
| width |  |  |  | 0 | Border width (only for ps.map output) |

## Source map

- `annealing.c`: `simulate_annealing@51`, `calc_label_overlap@147`, `do_label_overlap@185`
- `font.c`: `font_exists@17`, `free_freetypecap@29`, `find_font_from_freetypecap@42`
- `labels.c`: `labels_init@41`, `label_skyline@228`, `label_candidates@329`, `label_point_candidates@363`, `label_line_candidates@482`, `candidate_compare@760`, `label_avedist@841`, `label_flatness@882`, `label_pointover@981`, `label_candidate_overlap@1134`, `box_overlap@1220`, `box_overlap2@1244`
- `main.c`: `main@26`, `print_label@183`

## Documentation found in the project

<!-- source: v.label.sa.html -->

## DESCRIPTION

*v.label.sa* makes a label-file from a GRASS vector map with labels created from attributes in the attached table. The labels are placed in as optimal place as possible. The label file has the same syntax as the one created by [v.label](https://grass.osgeo.org/grass-stable/manuals/v.label.html)

## EXAMPLE

North Carolina example:

<div class="code">

    # get font names:
    d.font -L

    v.label.sa roadsmajor labels=roads_labels column=ROAD_NAME color=red \
               background=white size=250 font=Vera

    # set region:
    g.region raster=lsat7_2002_10 -p

    # display:
    d.rgb b=lsat7_2002_10 g=lsat7_2002_20 r=lsat7_2002_30
    d.vect roadsmajor col=yellow
    d.labels roads_labels

</div>

![Road labeling with v.label.sa](v_label_sa.jpg)  
*Road labeling with v.label.sa (Raleigh, North Carolina, USA, area)*

## REFERENCES

Edmondson, Christensen, Marks and Shieber: A General Cartographic Labeling Algorithm, Cartographica, Vol. 33, No. 4, Winter 1996, pp. 13-23 The algorithm works by the principle of Simulated Annealing.

## SEE ALSO

*[d.labels](https://grass.osgeo.org/grass-stable/manuals/d.labels.html), [v.label](https://grass.osgeo.org/grass-stable/manuals/v.label.html), [ps.map](https://grass.osgeo.org/grass-stable/manuals/ps.map.html)  
[Wikipedia article on simulated annealing](https://en.wikipedia.org/wiki/Simulated_Annealing)*  

## AUTHOR

Wolf Bergenheim

<!-- source: v.label.sa.md -->

## DESCRIPTION

*v.label.sa* makes a label-file from a GRASS vector map with labels
created from attributes in the attached table. The labels are placed in
as optimal place as possible. The label file has the same syntax as the
one created by
[v.label](https://grass.osgeo.org/grass-stable/manuals/v.label.html)

## EXAMPLE

North Carolina example:

```sh
# get font names:
d.font -L

v.label.sa roadsmajor labels=roads_labels column=ROAD_NAME color=red \
           background=white size=250 font=Vera

# set region:
g.region raster=lsat7_2002_10 -p

# display:
d.rgb b=lsat7_2002_10 g=lsat7_2002_20 r=lsat7_2002_30
d.vect roadsmajor col=yellow
d.labels roads_labels
```

![image-alt](v_label_sa.jpg)  
*Road labeling with v.label.sa (Raleigh, North Carolina, USA, area)*

## REFERENCES

Edmondson, Christensen, Marks and Shieber: A General Cartographic
Labeling Algorithm, Cartographica, Vol. 33, No. 4, Winter 1996, pp.
13-23 The algorithm works by the principle of Simulated Annealing.

## SEE ALSO

*[d.labels](https://grass.osgeo.org/grass-stable/manuals/d.labels.html),
[v.label](https://grass.osgeo.org/grass-stable/manuals/v.label.html),
[ps.map](https://grass.osgeo.org/grass-stable/manuals/ps.map.html)  
[Wikipedia article on simulated
annealing](https://en.wikipedia.org/wiki/Simulated_Annealing)*  

## AUTHOR

Wolf Bergenheim

