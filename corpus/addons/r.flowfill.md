# r.flowfill

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.flowfill`
> **Language**: make, python. Entry point: `r.flowfill.py`.
> **Status**: local source; not necessarily published online.

Moves water downhill into pools or the ocean/map edge

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input DEM |
| np | integer | yes |  |  | Number of processors to use (>= 3) |
| threshold | double | no |  | 0.001 | Threshold water-surface elevation change to conclude calculation |
| h_runoff | double | no |  |  | Initial depth of uniform runoff [thickness in map units] |
| h_runoff_raster | string | no |  |  | Initial depth of non-uniform runoff [thickness in map units] |
| ties | string | no |  | PREF | Tie-handling: counterclockwise from Northwest (PREF) or random (RAND) |
| ffpath | string | no |  | flowfill | Path to the FlowFill executable |
| output |  | no |  |  | Output DEM + pooled/remaining runoff |
| water |  | no |  |  | Output water depth at the end of the run |

## Source map

- `r.flowfill.py`: `main@114`

## Documentation found in the project

<!-- source: r.flowfill.html -->

## DESCRIPTION

*r.flowfill* runs the FlowFill code (Callaghan and Wickert, 2019) that moves water cell-by-cell to flood depressions in a DEM. It can be used as a simplified/cellular simulation of downslope flow (though not equivalent to physics-based approaches for flow) or as a tool to fill depressions in a DEM. For further information, see the README at <https://github.com/KCallaghan/FlowFill>.

## REFERENCES

Callaghan, K.~L., and A.~D. Wickert (in revision), Computing water flow through complex landscapes, part 1: Incorporating depressions in flow routing using FlowFill, *Earth Surface Dynamics Discussions*, doi:10.5194/esurf-2019-11.

## SEE ALSO

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html)  

## AUTHORS

Kerry L. Callaghan, Andrew D. Wickert

<!-- source: r.flowfill.md -->

## DESCRIPTION

*r.flowfill* runs the FlowFill code (Callaghan and Wickert, 2019) that
moves water cell-by-cell to flood depressions in a DEM. It can be used
as a simplified/cellular simulation of downslope flow (though not
equivalent to physics-based approaches for flow) or as a tool to fill
depressions in a DEM. For further information, see the README at
<https://github.com/KCallaghan/FlowFill>.

## REFERENCES

Callaghan, K.\~L., and A.\~D. Wickert (in revision), Computing water
flow through complex landscapes, part 1: Incorporating depressions in
flow routing using FlowFill, *Earth Surface Dynamics Discussions*,
doi:10.5194/esurf-2019-11.

## SEE ALSO

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html)  

## AUTHORS

Kerry L. Callaghan, Andrew D. Wickert

