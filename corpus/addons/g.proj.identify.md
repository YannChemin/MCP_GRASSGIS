# g.proj.identify

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.proj.identify`
> **Language**: make, python. Entry point: `g.proj.identify.py`.
> **Status**: local source; not necessarily published online.

Autoidentifies EPSG code from WKT CRS definition.

## Interface (from parser directives / C definitions)

Flags:

- `-p` Print projection info in Proj4 format
- `-w` Print projection info in WKT format
- `-s` Save as default EPSG in the current location

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| wkt |  | no |  |  | Name of input file with WKT definition |
| epsg | integer | no |  |  | Input EPSG code |

## Source map

- `g.proj.identify.py`: `writeEPSGtoPEMANENT@58`, `isPermanent@85`, `grassEpsg@92`, `wkt2standards@114`, `epsg2standards@135`, `main@144`

## Documentation found in the project

<!-- source: g.proj.identify.html -->

## DESCRIPTION

*g.proj.identify* allows to automaticaly identify the EPSG code from a given Well-Know Text (WKT) projection string stored in a file. The user can also print the EPSG code of the current location. The conversion from a given EPSG code to WKT and proj4 is supported.

## EXAMPLE

<div class="code">

    # print EPSG code of current Location - use without parameters
    g.proj.identify

    # identify EPSG code from WKT definition stored in file 'myproj.wkt'
    g.proj.identify wkt=myproj.wkt

    # print WKT and proj4 for given EPSG code, independent from current location
    g.proj.identify -p -w epsg=4326

</div>

## SEE ALSO

*[g.proj](https://grass.osgeo.org/grass-stable/manuals/g.proj.html), [m.proj](https://grass.osgeo.org/grass-stable/manuals/m.proj.html), [r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## AUTHORS

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2015](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentor: Martin Landa)

<!-- source: g.proj.identify.md -->

## DESCRIPTION

*g.proj.identify* allows to automaticaly identify the EPSG code from a
given Well-Know Text (WKT) projection string stored in a file. The user
can also print the EPSG code of the current location. The conversion
from a given EPSG code to WKT and proj4 is supported.

## EXAMPLE

```sh
# print EPSG code of current Location - use without parameters
g.proj.identify

# identify EPSG code from WKT definition stored in file 'myproj.wkt'
g.proj.identify wkt=myproj.wkt

# print WKT and proj4 for given EPSG code, independent from current location
g.proj.identify -p -w epsg=4326
```

## SEE ALSO

*[g.proj](https://grass.osgeo.org/grass-stable/manuals/g.proj.html),
[m.proj](https://grass.osgeo.org/grass-stable/manuals/m.proj.html),
[r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html),
[v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## AUTHORS

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the
Czech Technical University in Prague, developed during [Google Summer of
Code 2015](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS)
(mentor: Martin Landa)

