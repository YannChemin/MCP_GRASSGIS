# r.pi.nlm.circ

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.pi/r.pi.nlm.circ`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Creates a random landscape with defined attributes.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| size |  |  |  |  | Size of the map |
| landcover |  |  |  |  | Landcover in percent |
| count |  |  |  |  | Number of the patches to create |
| seed |  |  |  |  | Seed for random number generator |
| title |  |  |  |  | Title for resultant raster map |

## Source map

- `list.c`: `list_init@5`, `list_count@19`, `list_patch@24`, `list_add@29`, `list_get@39`, `list_set@55`, `list_insert@66`, `list_remove@82`, `list_indexOf@94`
- `main.c`: `print_buffer@19`, `print_list@42`, `plant@65`, `main@191`

## Documentation found in the project

<!-- source: r.pi.nlm.circ.html -->

## DESCRIPTION

*r.pi.nlm.circ* is a random patch generator. It creates a random landscape with defined attributes.

## NOTES

The user must specify the names of the raster map layers to be used for *input* and *output*, the *landcover*, the *size*, the *count* used, the *keyval* of the class of interest of the input raster map.

**Input**  
The *Input* is potentially used for Landcover, size and count.

**keyval**  
The *keyval* is used to compute landcover and count if not declared.

**landcover**  
The *landcover* defines the amount of cover, if not declared, the landcover of keyval of input is used.

**count**  
The *count* defines the amount of patches in the landscape, if not defined, the amount of patches in the input is used, if 0 is inserted, random amount of patches are created. Values from 1-n can be defined for a fixed number of patches.

**size**  
The *size* defines the size of the artificial landscape. If not declared the size of the actual region is taken.

**seed**  
The *seed* defiens the seed of random points. If all settings and the seed is fixed, then the patches won't be random anymore, but fixed. The user will receive everytime the same landscape.

**xxx**  
The *xxx* ....

**xxx**  
The *xxx* ....

## EXAMPLE

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## SEE ALSO

*[r.pi.nlm](r.pi.nlm.html), [r.pi.nlm.stats](r.pi.nlm.stats.html), [r.pi](r.pi.html)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

<!-- source: r.pi.nlm.circ.md -->

## DESCRIPTION

*r.pi.nlm.circ* is a random patch generator. It creates a random
landscape with defined attributes.

## NOTES

The user must specify the names of the raster map layers to be used for
*input* and *output*, the *landcover*, the *size*, the *count* used, the
*keyval* of the class of interest of the input raster map.

- **Input**  
    The *Input* is potentially used for Landcover, size and count.
- **keyval**  
    The *keyval* is used to compute landcover and count if not declared.
- **landcover**  
    The *landcover* defines the amount of cover, if not declared, the
    landcover of keyval of input is used.
- **count**  
    The *count* defines the amount of patches in the landscape, if not
    defined, the amount of patches in the input is used, if 0 is
    inserted, random amount of patches are created. Values from 1-n can
    be defined for a fixed number of patches.
- **size**  
    The *size* defines the size of the artificial landscape. If not
    declared the size of the actual region is taken.
- **seed**  
    The *seed* defiens the seed of random points. If all settings and
    the seed is fixed, then the patches won't be random anymore, but
    fixed. The user will receive everytime the same landscape.
- **xxx**  
    The *xxx* ....
- **xxx**  
    The *xxx* ....

## EXAMPLE

An example for the North Carolina sample dataset:

```sh
g.region -d
...
```

## SEE ALSO

*[r.pi.nlm](r.pi.nlm.md), [r.pi.nlm.stats](r.pi.nlm.stats.md),
[r.pi](r.pi.md)*

## AUTHORS

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

