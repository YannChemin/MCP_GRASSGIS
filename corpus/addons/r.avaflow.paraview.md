# r.avaflow.paraview

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/kostyanp95/r.avaflow/avaflow/r.avaflow.paraview`
> **Language**: make, python. Entry point: `r.avaflow.paraview.py`.
> **Status**: local source; not necessarily published online.

The mass flow simulation tool

**Keywords**: 3D display

## Interface (from parser directives / C definitions)

Flags:

- `-b` Basechange mode
- `-g` Glacier mode
- `-l` Layer mode
- `-p` Include paraview-based processing
- `-t` Tsunami mode

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| prefix | string | yes | no |  | Prefix for output files and folders |
| phases | string | no | no |  | Number of phases to be considered (1 or 3) |
| impactarea | string | no | no |  | Path to raster of observed impact area (1=yes, 2=no) |
| ortho | string | no | no |  | Path to orthophoto (RGB, 8bit unsigned) |
| time | string | yes | yes |  | Range of time steps to use (integer): minimum, maximum |
| hmin | string | yes | no |  | Minimum flow height to be displayed |
| href | string | yes | no |  | Reference flow height for display |
| htsun | string | no | no |  | Reference flow height for display of tsunami (only with flag t) |
| contoursh | string | no | yes |  | Flow height contours: minimum, maximum, interval (only with flag p) |
| contoursz | string | no | yes |  | Elevation contours: minimum, maximum, interval (only with flag p) |
| rgb | string | no | yes |  | RGB values for display of one-phase flow (R, G, B, each in the range 0.0-1.0) |

## Source map

- `r.avaflow.paraview.py`: `ErrorMessage@161`, `main@167`

## Documentation found in the project

<!-- source: r.avaflow.paraview.html -->

## DESCRIPTION

r.avaflow represents a GIS-supported open source software tool for the simulation of complex, cascading mass flows over arbitrary topography. It empoys the NOC-TVD numerical scheme (<a href="https://onlinelibrary.wiley.com/doi/abs/10.1002/zamm.200310123" target="_blank">Wang et al., 2004</a>) along with a Voellmy-type model, or with an enhanced version of the Pudasaini multi-phase flow model (<a href="https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2019JF005204" target="_blank">Pudasaini and Mergili, 2019</a>). Complementary functions include entrainment, deposition, stopping, and phase transformations. The starting mass may be defined through raster maps and/or hydrographs. r.avaflow includes the possibility to explore multi-core computing environments to run multiple simulations at once as a basis for parameter sensitivity analysis and optimization.

## SEE ALSO

Please visit the r.avaflow web site for further information and a detailed manual: <a href="https://www.avaflow.org/" target="_blank">avaflow.org</a>

## AUTHORS

<a href="https://www.mergili.at" target="_blank">Martin Mergili</a>, <a href="https://www.uni-graz.at/en/" target="_blank">University of Graz, Austria</a> and <a href="http://www2.geo.uni-bonn.de/members/pudasaini/" target="_blank">Shiva P. Pudasaini</a>, <a href="https://www.uni-bonn.de/" target="_blank">University of Bonn, Germany</a>

The support of Massimiliano Alvioli, Matthias Benedikt, Emmanuel Delage, Wolfgang Fellin, Jan-Thomas Fischer, Sigridur S. Gylfadottir, Andreas Huber, Ivan Marchesini, Markus Metz, Markus Neteler, Alexander Ostermann, and Matthias Rauter is acknowledged.

Funding 2014-2017: <a href="https://www.dfg.de/en/" target="_blank">German Research Foundation DFG</a> and <a href="https://www.fwf.ac.at/en/" target="_blank">Austrian Research Fund FWF</a>

© 2008-2022 The authors, © 2020-2022 The [University of Graz](https://www.uni-graz.at), © 2010-2021 The [BOKU University, Vienna](https://www.boku.ac.at), © 2015-2020 The [University of Vienna](http://univie.ac.at), © 2014-2022 The [University of Bonn](https://www.uni-bonn.de/), © 1999-2022 The [GRASS Development Team](https://grass.osgeo.org) and © 1993-2022 The [R Development Core Team](https://www.r-project.org/)

