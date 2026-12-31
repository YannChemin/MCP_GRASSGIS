# i.signature.copy

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.signature.copy`
> **Language**: make, python. Entry point: `i.signature.copy.py`.
> **Status**: local source; not necessarily published online.

Copies signature file from a group/subgroup to another group/subgroup.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| igroup |  | yes |  |  | Input group for signature file to copy |
| isubgroup |  | yes |  |  | Input subgroup for signature file to copy |
| isignature | string | yes |  |  | The name of the input signature file to copy |
| ogroup | string | yes |  |  | Output group where copy the signature file |
| osubgroup | string | yes |  |  | Output subgroup where copy the signature file |
| osignature | string | no |  |  | The name of the output signature file |

## Source map

- `i.signature.copy.py`: `main@77`

## Documentation found in the project

<!-- source: i.signature.copy.html -->

## DESCRIPTION

*i.signature.copy* copies a signature file from a group/subgroup to another group/subgroup.

## EXAMPLE

<div class="code">

    i.signature.copy igroup=name isubgroup=subname isignature=test ogroup=name2 osubgroup=subname2

</div>

## AUTHOR

Luca Delucchi

<!-- source: i.signature.copy.md -->

## DESCRIPTION

*i.signature.copy* copies a signature file from a group/subgroup to
another group/subgroup.

## EXAMPLE

```sh
i.signature.copy igroup=name isubgroup=subname isignature=test ogroup=name2 osubgroup=subname2
```

## AUTHOR

Luca Delucchi

