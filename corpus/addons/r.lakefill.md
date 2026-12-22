# r.lakefill

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/kostyanp95/r.avaflow/avaflow/r.lakefill`
> **Language**: make, python. Entry point: `r.lakefill.py`.
> **Status**: local source; not necessarily published online.

Script for filling lakes

**Keywords**: Lake

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| cellsize | string | no | no |  | Cell size (input, m) |
| elevation | string | yes | no |  | Name of elevation raster map (input, m) |
| lakedepth | string | yes | no |  | Name of lake control raster map (output) |
| seedcoords | string | no | yes |  | Comma-separated pair of coordinates of the seed of lake fill (x, y) |
| level | string | no | no |  | Lake level (m) |

## Source map

- `r.lakefill.py`: `main@79`

## Documentation found in the project

<!-- source: r.lakefill.html -->

## DESCRIPTION

r.avaflow represents a GIS-supported open source software tool for the simulation of complex, cascading mass flows over arbitrary topography. It empoys the NOC-TVD numerical scheme (<a href="https://onlinelibrary.wiley.com/doi/abs/10.1002/zamm.200310123" target="_blank">Wang et al., 2004</a>) along with a Voellmy-type model, or with an enhanced version of the Pudasaini multi-phase flow model (<a href="https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2019JF005204" target="_blank">Pudasaini and Mergili, 2019</a>). Complementary functions include entrainment, deposition, stopping, and phase transformations. The starting mass may be defined through raster maps and/or hydrographs. r.avaflow includes the possibility to explore multi-core computing environments to run multiple simulations at once as a basis for parameter sensitivity analysis and optimization.

## SEE ALSO

Please visit the r.avaflow web site for further information and a detailed manual: <a href="https://www.avaflow.org/" target="_blank">avaflow.org</a>

## AUTHORS

<a href="https://www.mergili.at" target="_blank">Martin Mergili</a>, <a href="https://www.uni-graz.at/en/" target="_blank">University of Graz, Austria</a> and <a href="http://www2.geo.uni-bonn.de/members/pudasaini/" target="_blank">Shiva P. Pudasaini</a>, <a href="https://www.uni-bonn.de/" target="_blank">University of Bonn, Germany</a>

The support of Massimiliano Alvioli, Matthias Benedikt, Emmanuel Delage, Wolfgang Fellin, Jan-Thomas Fischer, Sigridur S. Gylfadottir, Andreas Huber, Ivan Marchesini, Markus Metz, Markus Neteler, Alexander Ostermann, and Matthias Rauter is acknowledged.

Funding 2014-2017: <a href="https://www.dfg.de/en/" target="_blank">German Research Foundation DFG</a> and <a href="https://www.fwf.ac.at/en/" target="_blank">Austrian Research Fund FWF</a>

© 2008-2022 The authors, © 2020-2022 The [University of Graz](https://www.uni-graz.at), © 2010-2021 The [BOKU University, Vienna](https://www.boku.ac.at), © 2015-2020 The [University of Vienna](http://univie.ac.at), © 2014-2022 The [University of Bonn](https://www.uni-bonn.de/), © 1999-2022 The [GRASS Development Team](https://grass.osgeo.org) and © 1993-2022 The [R Development Core Team](https://www.r-project.org/)

