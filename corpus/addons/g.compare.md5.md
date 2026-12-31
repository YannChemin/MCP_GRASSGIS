# g.compare.md5

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.compare.md5`
> **Language**: make, python. Entry point: `g.compare.md5.py`.
> **Status**: local source; not necessarily published online.

Checks if two GRASS GIS maps are identical.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Return output in shell script style (0 fail, 1 success)
- `-c` Does not consider the color table for raster
- `-t` Does not consider the topology for vector

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of first map to check |
| binput | string | yes |  |  | Name of second map to check |
| type |  |  |  | raster |  |

## Source map

- `g.compare.md5.py`: `md5@64`, `checkfile@82`, `checkmd5@100`, `main@133`

## Documentation found in the project

<!-- source: g.compare.md5.html -->

## DESCRIPTION

*g.compare.md5* is a module that checks if two GRASS maps are identical. It uses the MD5 cryptographic hash function. For vector map layers it does not check if the attribute table(s) are identical, too.

## EXAMPLE

North Carolina example, with elevation map:

<div class="code">

    # copy a raster map
    g.copy raster=elevation,dem

    # now check and return TRUE
    g.compare.md5 ainput=elevation binput=dem

    # now change the color table
    r.colors map=dem color=srtm

    # check again and it should return FALSE
    g.compare.md5 ainput=elevation binput=dem

    # but when adding the -c flag (ignore color table), TRUE is returned
    g.compare.md5 -c ainput=elevation binput=dem

</div>

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach, Research and Innovation Centre, Department of Biodiversity and Molecular Ecology, [GIS and Remote Sensing Unit](https://web.archive.org/web/20151217025426/https://gis.cri.fmach.it/), Italy

<!-- source: g.compare.md5.md -->

## DESCRIPTION

*g.compare.md5* is a module that checks if two GRASS maps are identical.
It uses the MD5 cryptographic hash function. For vector map layers it
does not check if the attribute table(s) are identical, too.

## EXAMPLE

North Carolina example, with elevation map:

```sh
# copy a raster map
g.copy raster=elevation,dem

# now check and return TRUE
g.compare.md5 ainput=elevation binput=dem

# now change the color table
r.colors map=dem color=srtm

# check again and it should return FALSE
g.compare.md5 ainput=elevation binput=dem

# but when adding the -c flag (ignore color table), TRUE is returned
g.compare.md5 -c ainput=elevation binput=dem
```

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach, Research and Innovation Centre,
Department of Biodiversity and Molecular Ecology, [GIS and Remote
Sensing
Unit](https://web.archive.org/web/20151217025426/https://gis.cri.fmach.it/),
Italy

