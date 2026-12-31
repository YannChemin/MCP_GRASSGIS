# v.in.redwg

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.redwg`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of DWG file

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| layers |  |  |  |  | List of layers to import |

## Source map

- `entity.c`: `getEntTypeName@54`, `write_line@191`, `is_low_level@310`
- `main.c`: `main@59`, `list_layers@232`, `import_object@261`

## Documentation found in the project

<!-- source: v.in.redwg.html -->

## DESCRIPTION

*v.in.redwg* imports DWG files into GRASS.

## EXAMPLE

<div class="code">

    v.in.redwg input=map.dwg output=map

</div>

## NOTES

v.in.redwg **does not require OpenDWG or any proprietary software**. It requires [LibreDWG](https://www.gnu.org/software/libredwg), which is released under the GNU GPLv3.****

You need to download, compile and install (check website) LibreDWG and use the related `configure` options to tell GRASS about it (warning: configure options not implemented yet)

<div class="code">

       ./configure \
       ... \
       --with-libredwg \
       --with-libredwg-includes=/usr/include \

</div>

Then run *make* to compile this module.

Not all entity types are supported (warning printed).

## AUTHOR

Rodrigo Rodrigues da Silva (pitanga at members dot fsf dot org), São Paulo, Brazil  
based on original code by Radim Blazek, ITC-Irst, Trento, Italy

<!-- source: v.in.redwg.md -->

## DESCRIPTION

*v.in.redwg* imports DWG files into GRASS.

## EXAMPLE

```sh
v.in.redwg input=map.dwg output=map
```

## NOTES

v.in.redwg **does not require OpenDWG or any proprietary software**. It
requires [LibreDWG](https://www.gnu.org/software/libredwg), which is
released under the GNU GPLv3.****

You need to download, compile and install (check website) LibreDWG and
use the related `configure` options to tell GRASS about it (warning:
configure options not implemented yet)

```sh
   ./configure \
   ... \
   --with-libredwg \
   --with-libredwg-includes=/usr/include \
```

Then run *make* to compile this module.

Not all entity types are supported (warning printed).

## AUTHOR

Rodrigo Rodrigues da Silva (pitanga at members dot fsf dot org), São
Paulo, Brazil  
based on original code by Radim Blazek, ITC-Irst, Trento, Italy

