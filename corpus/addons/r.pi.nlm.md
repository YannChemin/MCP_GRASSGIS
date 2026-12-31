# r.pi.nlm

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.nlm`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Creates a random generated map with values 0 or 1

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| keyval |  |  |  |  |  |
| nullval |  |  |  |  | Values marking areas from the input file,  |
| landcover |  |  |  |  | Landcover in percent |
| sharpness |  |  |  |  | Small values produce smooth structures, great values |
| seed |  |  |  |  | Seed for random number generator |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `func.c`: `GetCell@3`, `SetCell@18`, `UpSample@52`, `MinMax@85`, `CutValues@105`, `FractalIter@194`
- `list.c`: `list_init@5`, `list_count@19`, `list_patch@24`, `list_add@29`, `list_get@39`, `list_set@55`, `list_insert@66`, `list_remove@82`, `list_remove_range@94`, `list_indexOf@111`, `list_shuffle@126`
- `main.c`: `main@19`

## Documentation found in the project

<!-- source: r.pi.nlm.html -->

## DESCRIPTION

Creates a random generated map with values 0 or 1" "by given landcover and agglomeration value.

## NOTES

Related to r.pi.nlm.circ but using fractal landscapes instead of circular growth. Per default the size of the whole region is used for generating a random landscape, this can be constraint by assigning a class in a raster map with acts as mask for the generation of the random landscape (*nullval*). The landcover can be set manually, randomly or be taken from the input class coverage. The agglomeration level (*sharpness*) can be set manually or randomly. If similar random landscape with differing e.g. percentage coverage should be generated, then the *seed* can be set using any number and reused for any subsequent analysis.

## EXAMPLE

An example for the North Carolina sample dataset: A random landscape with random percentage coverage and agglomeration factor:  

<div class="code">

    r.pi.nlm output=nlm.1 landcover=50

</div>

A random landscape is generated using the percentage coverage of class 5. The agglomeration factor is set randomly:  

<div class="code">

    r.pi.nlm input=landclass96 output=nlm.2 keyval=5

</div>

## SEE ALSO

*[r.pi.nlm.circ](r.pi.nlm.circ.html), [r.pi.nlm.stats](r.pi.nlm.stats.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.nlm.md -->

## DESCRIPTION

Creates a random generated map with values 0 or 1" "by given landcover
and agglomeration value.

## NOTES

Related to r.pi.nlm.circ but using fractal landscapes instead of
circular growth. Per default the size of the whole region is used for
generating a random landscape, this can be constraint by assigning a
class in a raster map with acts as mask for the generation of the random
landscape (*nullval*). The landcover can be set manually, randomly or be
taken from the input class coverage. The agglomeration level
(*sharpness*) can be set manually or randomly. If similar random
landscape with differing e.g. percentage coverage should be generated,
then the *seed* can be set using any number and reused for any
subsequent analysis.

## EXAMPLE

An example for the North Carolina sample dataset: A random landscape
with random percentage coverage and agglomeration factor:  

```sh
r.pi.nlm output=nlm.1 landcover=50
```

A random landscape is generated using the percentage coverage of class
5. The agglomeration factor is set randomly:  

```sh
r.pi.nlm input=landclass96 output=nlm.2 keyval=5
```

## SEE ALSO

*[r.pi.nlm.circ](r.pi.nlm.circ.md), [r.pi.nlm.stats](r.pi.nlm.stats.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

