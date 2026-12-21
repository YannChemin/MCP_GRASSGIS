# v.in.gadm

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/v.in.gadm`
> **Language**: make, python. Entry point: `v.in.gadm.py`.
> **Status**: local source; not necessarily published online.

Downloads GADM global administrative boundaries and imports them.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List available layers in the GADM GeoPackage and exit
- `-f` Force re-download and re-extraction of the GADM archive
- `-o` Override projection check (use current project's projection)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  | https://geodata.ucdavis.edu/gadm/gadm4.1/gadm_410-gpkg.zip | URL of the GADM GeoPackage zip archive |
| directory |  | yes |  | $HOME/GISDATA | Directory to store the downloaded and extracted GADM data |
| layer | string | no |  |  | Name of the layer within the GADM GeoPackage to import |
| extent | string |  |  | input | Output extent |
| snap | double |  |  |  | A suitable threshold is estimated during import if not specified |

## Source map

- `v.in.gadm.py`: `download@90`, `extract@104`, `list_layers@120`, `main@144`

## Documentation found in the project

<!-- source: v.in.gadm.html -->

## DESCRIPTION

*v.in.gadm* downloads the [GADM](https://gadm.org/) 4.1 global administrative boundaries GeoPackage archive, extracts it, and imports one of its layers into the current GRASS project/mapset using [v.import](v.import.html).

By default the archive is downloaded from <https://geodata.ucdavis.edu/gadm/gadm4.1/gadm_410-gpkg.zip> into **directory** (default `$HOME/GISDATA`). If a matching archive already exists in that directory it is reused; use the *-f* flag to force a fresh download and extraction.

The default archive contains a single layer (`gadm_410`) holding all 356,508 administrative boundary features worldwide, at their finest available level, with one attribute column per administrative level (`GID_0`/`NAME_0` for the country, `GID_1`/`NAME_1` for the first subdivision, and so on up to level 5). When the GeoPackage contains only one layer it is selected automatically; the **layer** option only needs to be set for GeoPackages that hold several layers (e.g. per-country GADM downloads). Use the *-l* flag to list the layer names available in the downloaded GeoPackage without importing anything.

Since all administrative levels are already columns of a single flat layer, splitting out a given level (e.g. country boundaries only) is a matter of running [v.extract](v.extract.html) or [v.dissolve](v.dissolve.html) on the imported map using the corresponding `GID_`/`NAME_` column, rather than of choosing a different layer name.

## EXAMPLES

Import the GADM boundaries (downloads the archive into `$HOME/GISDATA` if not already present, and auto-selects the single available layer):

<div class="code">

    v.in.gadm output=gadm_410

</div>

Limit the import to the current region:

<div class="code">

    v.in.gadm output=gadm_410 extent=region

</div>

Dissolve the imported boundaries to the country level (GID_0):

<div class="code">

    v.dissolve input=gadm_410 column=GID_0 output=gadm_countries

</div>

List the layers available in the GADM GeoPackage without importing:

<div class="code">

    v.in.gadm -l

</div>

Force re-download of the archive, e.g. after a new GADM release:

<div class="code">

    v.in.gadm -f output=gadm_410

</div>

## SEE ALSO

*[v.import](v.import.html), [v.in.ogr](v.in.ogr.html), [v.extract](v.extract.html), [v.dissolve](v.dissolve.html)*

## AUTHORS

Yann Chemin

<!-- source: v.in.gadm.md -->

## DESCRIPTION

*v.in.gadm* downloads the [GADM](https://gadm.org/) 4.1 global
administrative boundaries GeoPackage archive, extracts it, and imports
one of its layers into the current GRASS project/mapset using
*[v.import](v.import.md)*.

By default the archive is downloaded from
<https://geodata.ucdavis.edu/gadm/gadm4.1/gadm_410-gpkg.zip> into
**directory** (default `$HOME/GISDATA`). If a matching archive already
exists in that directory it is reused; use the **-f** flag to force a
fresh download and extraction.

The default archive contains a single layer (`gadm_410`) holding all
356,508 administrative boundary features worldwide, at their finest
available level, with one attribute column per administrative level
(`GID_0`/`NAME_0` for the country, `GID_1`/`NAME_1` for the first
subdivision, and so on up to level 5). When the GeoPackage contains only
one layer it is selected automatically; the **layer** option only needs
to be set for GeoPackages that hold several layers (e.g. per-country
GADM downloads). Use the **-l** flag to list the layer names available
in the downloaded GeoPackage without importing anything.

Since all administrative levels are already columns of a single flat
layer, splitting out a given level (e.g. country boundaries only) is a
matter of running *[v.extract](v.extract.md)* or *[v.dissolve](v.dissolve.md)*
on the imported map using the corresponding `GID_`/`NAME_` column,
rather than of choosing a different layer name.

## EXAMPLES

Import the GADM boundaries (downloads the archive into `$HOME/GISDATA`
if not already present, and auto-selects the single available layer):

```sh
v.in.gadm output=gadm_410
```

Limit the import to the current region:

```sh
v.in.gadm output=gadm_410 extent=region
```

Dissolve the imported boundaries to the country level (GID_0):

```sh
v.dissolve input=gadm_410 column=GID_0 output=gadm_countries
```

List the layers available in the GADM GeoPackage without importing:

```sh
v.in.gadm -l
```

Force re-download of the archive, e.g. after a new GADM release:

```sh
v.in.gadm -f output=gadm_410
```

## SEE ALSO

*[v.import](v.import.md), [v.in.ogr](v.in.ogr.md), [v.extract](v.extract.md),
[v.dissolve](v.dissolve.md)*

## AUTHORS

Yann Chemin

