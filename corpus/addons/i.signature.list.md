# i.signature.list

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.signature.list`
> **Language**: make, python. Entry point: `i.signature.list.py`.
> **Status**: local source; not necessarily published online.

Lists signature file of a group/subgroup.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Return in shell script style, it require group and subgroup options

## Source map

- `i.signature.list.py`: `main@47`

## Documentation found in the project

<!-- source: i.signature.list.html -->

## DESCRIPTION

*i.signature.list* lists the name(s) of signature file(s) of a group and subgroup. If the **group** and **subgroup** options are not set the module will iterate over all available groups and subgroups.

## EXAMPLE

<div class="code">

    i.signature.list group=name subgroup=subname

</div>

## AUTHOR

Luca Delucchi

<!-- source: i.signature.list.md -->

## DESCRIPTION

*i.signature.list* lists the name(s) of signature file(s) of a group and
subgroup. If the **group** and **subgroup** options are not set the
module will iterate over all available groups and subgroups.

## EXAMPLE

```sh
i.signature.list group=name subgroup=subname
```

## AUTHOR

Luca Delucchi

