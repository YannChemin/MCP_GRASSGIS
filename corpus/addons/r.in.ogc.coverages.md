# r.in.ogc.coverages

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.in.ogc/r.in.ogc.coverages`
> **Language**: make, python. Entry point: `r.in.ogc.coverages.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports data from OGC API Coverages server.

## Interface (from parser directives / C definitions)

Flags:

- `-l` Get layers from the server

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  |  | URL of OGC API Coverages server |
| layer | string |  |  |  | Layer to request from server |

## Source map

- `r.in.ogc.coverages.py`: `main@49`

## Documentation found in the project

<!-- source: r.in.ogc.coverages.html -->

## DESCRIPTION

*r.in.ogc.coverages* is able to import data from an OGC API Coverages Service.

## EXAMPLES

<div class="code">

    r.in.ogc.coverages url=https://test.cubewerx.com/cubewerx/cubeserv/demo/ogcapi/Daraa -l

    r.in.ogc.coverages url=https://test.cubewerx.com/cubewerx/cubeserv/demo/ogcapi/Daraa layer=Daraa_DTED output=Daraa_DTED

</div>

## SEE ALSO

More info about <a href="https://ogcapi.ogc.org/coverages/" target="blank">OGC API Coverages</a>. *[r.in.ogc](r.in.ogc.html), [v.in.ogc](v.in.ogc.html)*

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach, during Joint OGC OSGeo ASF Code Sprint 2021.

<!-- source: r.in.ogc.coverages.md -->

## DESCRIPTION

*r.in.ogc.coverages* is able to import data from an OGC API Coverages
Service.

## EXAMPLES

```sh
r.in.ogc.coverages url=https://test.cubewerx.com/cubewerx/cubeserv/demo/ogcapi/Daraa -l

r.in.ogc.coverages url=https://test.cubewerx.com/cubewerx/cubeserv/demo/ogcapi/Daraa layer=Daraa_DTED output=Daraa_DTED
```

## SEE ALSO

More info about [OGC API Coverages](https://ogcapi.ogc.org/coverages/).
*[r.in.ogc](r.in.ogc.md), [v.in.ogc](v.in.ogc.md)*

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach, during Joint OGC OSGeo ASF Code
Sprint 2021.

