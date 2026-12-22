# g.message.stdout

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/g.message.stdout`
> **Language**: make, python, shell. Entry point: `g.message.stdout.py`.
> **Status**: local source; not necessarily published online.

This module writes a message to stdout.

**Label**: Prints a message to stdout

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| string | string | yes | no |  | Message is printed on GRASS_VERBOSE>=2 |

## Source map

- `g.message.stdout.py`: `main@46`

## Documentation found in the project

<!-- source: g.message.stdout.html -->

## DESCRIPTION

*g.message.stdout* is a module which writes a message to stdout instead of the default stderr used by *g.message*.

## EXAMPLES

### Write message to stdout

<div class="code">

    g.message.stdout message="Hello World"

</div>

## SEE ALSO

*[g.message](https://grass.osgeo.org/grass-stable/manuals/g.message.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: g.message.stdout.md -->

## DESCRIPTION

*g.message.stdout* is a module which writes a message to stdout instead
of the default stderr used by *g.message*.

## EXAMPLES

### Write message to stdout

```sh
g.message.stdout message="Hello World"
```

## SEE ALSO

*[g.message](https://grass.osgeo.org/grass-stable/manuals/g.message.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

