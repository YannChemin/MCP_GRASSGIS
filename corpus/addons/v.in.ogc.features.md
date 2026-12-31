# v.in.ogc.features

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.ogc/v.in.ogc.features`
> **Language**: make, python. Entry point: `v.in.ogc.features.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports data from OGC API Features server.

## Interface (from parser directives / C definitions)

Flags:

- `-l` Get layers from the server

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  |  | URL of OGC API Features server |
| layer | string |  |  |  | Layer to request from server |

## Source map

- `v.in.ogc.features.py`: `main@50`

## Documentation found in the project

<!-- source: v.in.ogc.features.html -->

## DESCRIPTION

*v.in.ogc.features* in able to import data from an OGC API Features Service.

## EXAMPLES

<div class="code">

    v.in.ogc.features -l url=https://demo.pygeoapi.io/stable

    v.in.ogc.features url=https://demo.pygeoapi.io/stable layers=lakes output=large_lakes

</div>

## SEE ALSO

More info about <a href="https://ogcapi.ogc.org/features/" target="blank">OGC API Features</a>. *[v.in.ogc.coverages](v.in.ogc.coverages.html), [r.in.ogc](r.in.ogc.html)*

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach, during Joint OGC OSGeo ASF Code Sprint 2021.

<!-- source: v.in.ogc.features.md -->

## DESCRIPTION

*v.in.ogc.features* in able to import data from an OGC API Features
Service.

## EXAMPLES

```sh
v.in.ogc.features -l url=https://demo.pygeoapi.io/stable

v.in.ogc.features url=https://demo.pygeoapi.io/stable layers=lakes output=large_lakes
```

## SEE ALSO

More info about [OGC API Features](https://ogcapi.ogc.org/features/).
*[v.in.ogc.coverages](v.in.ogc.coverages.md), [r.in.ogc](r.in.ogc.md)*

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach, during Joint OGC OSGeo ASF Code
Sprint 2021.

