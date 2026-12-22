# r.avaflow

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/kostyanp95/r.avaflow/avaflow/r.avaflow`
> **Language**: make, python. Entry point: `r.avaflow.py`.
> **Status**: local source; not necessarily published online.

The mass flow simulation tool

**Keywords**: Numerical simulation

## Interface (from parser directives / C definitions)

Flags:

- `-a` Map plots of pressure and kinetic energy
- `-e` Model execution
- `-k` Keep result GRASS raster maps
- `-m` Multiple model runs
- `-t` Map plots of impact wave or tsunami height
- `-v` Evaluation and visualization

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| prefix | string | no | no |  | Prefix for output files and folders |
| cores | string | no | no |  | Number of cores to be used for multiple model runs |
| cellsize | string | no | no |  | Cell size in metres |
| phases | string | no | yes |  | Phase(s) to be considered (maximum 3, comma-separated, x = mixture, s = solid, fs = fine solid, f = fluid, m = multi-phase) |
| gravity | string | no | no |  | Gravity (m/s2) |
| limiter | string | no | no |  | Numerical limiter (1 = Minmod limiter, 2 = Superbee limiter, 3 = Woodward limiter, 4 = van Leer limiter) |
| layers | string | no | no |  | Layer mode (0 = no, 1 = yes) |
| controls | string | no | yes |  | Controls (comma-separated) |
| aoicoords | string | no | yes |  | Set of coordinates delineating area of interest (N,S,E,W) |
| elevation | string | no | no |  | Name of elevation raster map |
| hrelease | string | no | no |  | Name of release height raster map |
| rhrelease1 | string | no | yes |  | Ratio(s) of PHASE 1 release height (comma-separated) |
| vhrelease | string | no | yes |  | Variation of release height (comma-separated) |
| hrelease1 | string | no | no |  | Name of PHASE 1 release height raster map |
| hrelease2 | string | no | no |  | Name of PHASE 2 release height raster map |
| hrelease3 | string | no | no |  | Name of PHASE 3 release height raster map |
| trelease | string | no | no |  | Release time raster map |
| trelstop | string | no | no |  | Release hydrograph stop time raster map |
| tslide | string | no | no |  | Time of initial sliding raster map |
| tstop | string | no | no |  | Stopping time raster map |
| vinx | string | no | no |  | Name of release velocity in x direction raster map |
| viny | string | no | no |  | Name of release velocity in y direction raster map |
| vinx1 | string | no | no |  | Name of PHASE 1 release velocity in x direction raster map |
| viny1 | string | no | no |  | Name of PHASE 1 release velocity in y direction raster map |
| vinx2 | string | no | no |  | Name of PHASE 2 release velocity in x direction raster map |
| viny2 | string | no | no |  | Name of PHASE 2 release velocity in y direction raster map |
| vinx3 | string | no | no |  | Name of PHASE 3 release velocity in x direction raster map |
| viny3 | string | no | no |  | Name of PHASE 3 release velocity in y direction raster map |
| hentrmax | string | no | no |  | Name of maximum height of entrainment raster map (comma-separated) |
| rhentrmax1 | string | no | no |  | Ratio(s) of maximum height of PHASE 1 entrainment (comma-separated) |
| vhentrmax | string | no | yes |  | Variation of maximum height of entrainment (comma-separated) |
| hentrmax1 | string | no | no |  | Name of maximum height of PHASE 1 entrainment raster map |
| hentrmax2 | string | no | no |  | Name of maximum height of PHASE 2 entrainment raster map |
| hentrmax3 | string | no | no |  | Name of maximum height of PHASE 3 entrainment raster map |
| density | string | no | yes |  | Density parameters (comma-separated) |
| friction | string | no | yes |  | Friction parameters (comma-separated) |
| viscosity | string | no | yes |  | Viscosity parameters (comma-separated) |
| basal | string | no | yes |  | Basal surface parameters (comma-separated) |
| transformation | string | no | yes |  | Phase transformation parameters (comma-separated) |
| dynfric | string | no | yes |  | Parameters for the dynamic adaptation of friction (comma-separated) |
| slidepar | string | no | yes |  | Parameters for initial sliding (search radius, exponent for weighting, coefficient for deformation) |
| special | string | no | yes |  | Special parameters (comma-separated) |
| phi1 | string | no | no |  | Name of internal friction angle of PHASE 1 raster map |
| phi2 | string | no | no |  | Name of internal friction angle of PHASE 2 raster map |
| phi3 | string | no | no |  | Name of internal friction angle of PHASE 3 raster map |
| delta1 | string | no | no |  | Name of basal friction angle of PHASE 1 raster map |
| delta2 | string | no | no |  | Name of basal friction angle of PHASE 2 raster map |
| delta3 | string | no | no |  | Name of basal friction angle of PHASE 3 raster map |
| tufri | string | no | no |  | Name of turbulent friction coefficient raster map |
| ny1 | string | no | no |  | Name of viscosity of PHASE 1 raster map |
| ny2 | string | no | no |  | Name of viscosity of PHASE 2 raster map |
| ny3 | string | no | no |  | Name of viscosity of PHASE 3 raster map |
| ambdrag | string | no | no |  | Name of ambient drag coefficient raster map |
| flufri | string | no | no |  | Name of fluid friction coefficient raster map |
| centr | string | no | no |  | Name of entrainment coefficient raster map |
| cvshear | string | no | no |  | Name of shear velocity coefficient raster map |
| deltab | string | no | no |  | Name of basal friction difference raster map |
| ctrans12 | string | no | no |  | Name of PHASE 1-PHASE 2 transformation coefficient raster map |
| ctrans13 | string | no | no |  | Name of PHASE 1-PHASE 3 transformation coefficient raster map |
| ctrans23 | string | no | no |  | Name of PHASE 2-PHASE 3 transformation coefficient raster map |
| zones | string | no | no |  | Zones raster map |
| impactarea | string | no | no |  | Name of observed impact area raster map |
| hdeposit | string | no | no |  | Name of observed deposit height raster map |
| hydrograph | string | no | yes |  | Path(es) to hydrograph file(s) |
| hydrocoords | string | no | yes |  | Pairs of coordinates of hydrograph(s) (x1, y1, x2, y2, ...) |
| adaptograph | string | no | no |  | Path(es) to adaptograph file(s) |
| frictiograph | string | no | no |  | Path(es) to frictiograph file(s) |
| transformograph | string | no | no |  | Path(es) to transformograph file(s) |
| sampling | string | no | no |  | Type of parameter sampling (positive number = random, 0 = controlled, negative number = OAT) |
| cfl | string | no | yes |  | CFL criterion, initial time step length (s) |
| time | string | no | yes |  | Time interval (s), stop for writing output (s) |
| slomo | string | no | no |  | Factor for slow motion |
| thresholds | string | no | yes |  | Lower thresholds for display of flow height, kinetic energy and pressure (comma-separated) |
| profile | string | no | yes |  | Pairs of coordinates for profile plots (x1,y1,x2,y2,...) |
| ctrlpoints | string | no | yes |  | Pairs of coordinates for control points (x1,y1,x2,y2,...) |
| reftime | string | no | yes |  | Reference time of reach for each control point (t1,t2,...) |
| phexagg | string | no | no |  | Exaggeration of flow height in profile plots |
| orthophoto | string | no | no |  | Path to orthophoto tiff image |
| visualization | string | no | yes |  | Parameters for visualization |

## Source map

- `r.avaflow.py`: `which@764`, `ErrorMessage@808`, `StartBatch@825`, `process_data@833`, `corrasc@856`, `writeparam@888`, `main@1201`

## Documentation found in the project

<!-- source: r.avaflow.html -->

## DESCRIPTION

r.avaflow represents a GIS-supported open source software tool for the simulation of complex, cascading mass flows over arbitrary topography. It empoys the NOC-TVD numerical scheme (<a href="https://onlinelibrary.wiley.com/doi/abs/10.1002/zamm.200310123" target="_blank">Wang et al., 2004</a>) along with a Voellmy-type model, or with an enhanced version of the Pudasaini multi-phase flow model (<a href="https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2019JF005204" target="_blank">Pudasaini and Mergili, 2019</a>). Complementary functions include entrainment, deposition, stopping, and phase transformations. The starting mass may be defined through raster maps and/or hydrographs. r.avaflow includes the possibility to explore multi-core computing environments to run multiple simulations at once as a basis for parameter sensitivity analysis and optimization.

## SEE ALSO

Please visit the r.avaflow web site for further information and a detailed manual: <a href="https://www.avaflow.org/" target="_blank">avaflow.org</a>

## AUTHORS

<a href="https://www.mergili.at" target="_blank">Martin Mergili</a>, <a href="https://www.uni-graz.at/en/" target="_blank">University of Graz, Austria</a> and <a href="http://www2.geo.uni-bonn.de/members/pudasaini/" target="_blank">Shiva P. Pudasaini</a>, <a href="https://www.uni-bonn.de/" target="_blank">University of Bonn, Germany</a>

The support of Massimiliano Alvioli, Matthias Benedikt, Emmanuel Delage, Wolfgang Fellin, Jan-Thomas Fischer, Sigridur S. Gylfadottir, Andreas Huber, Ivan Marchesini, Markus Metz, Markus Neteler, Alexander Ostermann, and Matthias Rauter is acknowledged.

Funding 2014-2017: <a href="https://www.dfg.de/en/" target="_blank">German Research Foundation DFG</a> and <a href="https://www.fwf.ac.at/en/" target="_blank">Austrian Research Fund FWF</a>

© 2008-2022 The authors, © 2020-2022 The [University of Graz](https://www.uni-graz.at), © 2010-2021 The [BOKU University, Vienna](https://www.boku.ac.at), © 2015-2020 The [University of Vienna](http://univie.ac.at), © 2014-2022 The [University of Bonn](https://www.uni-bonn.de/), © 1999-2022 The [GRASS Development Team](https://grass.osgeo.org) and © 1993-2022 The [R Development Core Team](https://www.r-project.org/)

