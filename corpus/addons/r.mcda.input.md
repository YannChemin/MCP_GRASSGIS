# r.mcda.input

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.mcda.input`
> **Language**: make, python. Entry point: `r.mcda.input.py`.
> **Status**: local source; not necessarily published online.

Generates a raster map classified with Dominance Rough Set Approach. Use *.rls file from JAMM, 4eMka2 etc.

## Interface (from parser directives / C definitions)

Flags:

- `-k` file *.rls from software 4eMka2
- `-j` file *.rls from software jMAF (NOT YET IMPLEMENTED)
- `-l` do not remove single rules in vector format

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes |  |  | File name with rules (*.rls) |
| output | string | yes |  |  | output classified raster map |

## Source map

- `r.mcda.input.py`: `parser_4eMka2_rule@57`, `parser_JAMM_rule@93`, `parser_mapcalc@97`, `clean_rules@106`, `patch_georules@121`, `main@153`

## Documentation found in the project

<!-- source: r.mcda.input.html -->

## DESCRIPTION

The *r.mcda.input* module will read a \*rls file output from jMAF, JAMM or 4eMka2 sofware [Laboratory of Intelligent Decision Support Systems - Poznan University.](http://idss.cs.put.poznan.pl/) and returns maps of the rules

*(GRASS python Script)*

## NOTES

## TODO

## SEE ALSO

*[r.roughset](r.roughset.html), [r.mcda.regime](r.mcda.regime.html), [r.mcda.fuzzy](r.mcda.fuzzy.html) [r.mcda.electre](r.mcda.electre.html), [r.mcda.ahp](r.mcda.ahp.html) [r.mcda.roughset](r.mcda.roughset.html) [r.mcda.input](r.mcda.input.html) [r.mcda.output](r.mcda.output.html)*

## AUTHORS

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

<!-- source: r.mcda.input.md -->

## DESCRIPTION

The *r.mcda.input* module will read a \*rls file output from jMAF, JAMM
or 4eMka2 sofware [Laboratory of Intelligent Decision Support Systems -
Poznan University.](http://idss.cs.put.poznan.pl/) and returns maps of
the rules

## SEE ALSO

*[r.roughset](r.roughset.md), [r.mcda.regime](r.mcda.regime.md),
[r.mcda.fuzzy](r.mcda.fuzzy.md) [r.mcda.electre](r.mcda.electre.md),
[r.mcda.ahp](r.mcda.ahp.md) [r.mcda.roughset](r.mcda.roughset.md)
[r.mcda.input](r.mcda.input.md) [r.mcda.output](r.mcda.output.md)*

## AUTHORS

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

