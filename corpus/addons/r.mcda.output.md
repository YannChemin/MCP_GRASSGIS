# r.mcda.output

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.mcda.output`
> **Language**: make, python. Entry point: `r.mcda.output.py`.
> **Status**: local source; not necessarily published online.

Exports criteria raster maps and decision raster map in a *.isf file (e.g. 4eMka2, jMAF) for dominance rough set approach analysis.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | yes |  | Name of criteria raster maps |
| character | string | yes |  |  | gain,cost,none |
| name | string | yes |  |  | Name of decision raster map |
| name | string | yes |  | infosys.isf | Name for output file (*.isf file, Information System) |

## Source map

- `r.mcda.output.py`: `main@63`

## Documentation found in the project

<!-- source: r.mcda.output.html -->

## DESCRIPTION

The *r.mcda.output* module will export raster maps as a \*isf file readable in jMAF, JAMM or 4eMka2 sofware [Laboratory of Intelligent Decision Support Systems - Poznan University.](http://idss.cs.put.poznan.pl/)

*(GRASS python Script)*

## NOTES

This module, as all GRASS raster modules, will export cells based on the current region settings. See the *g.region* module for details.

## TODO

## SEE ALSO

*[r.roughset](r.roughset.html), [r.mcda.regime](r.mcda.regime.html) [r.mcda.fuzzy](r.mcda.fuzzy.html) [r.mcda.electre](r.mcda.electre.html) [r.mcda.roughset](r.mcda.roughset.html), [r.mcda.input](r.mcda.input.html)*

## AUTHORS

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

<!-- source: r.mcda.output.md -->

## DESCRIPTION

The *r.mcda.output* module will export raster maps as a \*isf file
readable in jMAF, JAMM or 4eMka2 sofware [Laboratory of Intelligent
Decision Support Systems - Poznan
University.](http://idss.cs.put.poznan.pl/)

## NOTES

This module, as all GRASS raster modules, will export cells based on the
current region settings. See the *g.region* module for details.

## SEE ALSO

*[r.roughset](r.roughset.md), [r.mcda.regime](r.mcda.regime.md)
[r.mcda.fuzzy](r.mcda.fuzzy.md) [r.mcda.electre](r.mcda.electre.md)
[r.mcda.roughset](r.mcda.roughset.md), [r.mcda.input](r.mcda.input.md)*

## AUTHORS

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

