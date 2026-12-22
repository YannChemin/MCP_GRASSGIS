# r.incora.change

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.incora/r.incora.change`
> **Language**: make, python. Entry point: `r.incora.change.py`.
> **Status**: local source; not necessarily published online.

Runs r.change.stats and does post processing for incora.

## Interface (from parser directives / C definitions)

Flags:

- `-f` Filter change detection product using a mode filter of size window_size

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  |  |  |  | It is assumed that the second raster is the later one |
| output_cd |  | no | no |  | Name of total output change detection map |
| output_water |  | no | no |  | Name of output change detection map of water areas |
| output_bu |  | no | no |  | Name of output change detection map of built-up areas |
| output_forest |  | no | no |  | Name of output change detection map of forest areas |
| output_lowveg |  | no | no |  | Name of output change detection map of low vegetation areas |
| output_bare |  | no | no |  | Name of output change detection map of bare soil areas |
| output_agr |  | no | no |  | Name of output change detection map of agriculture areas |
| minsize | string | no | no | 1.0 | Smaller areas will be deleted from the output raster(s) |
| mode_winsize | integer | no | no | 3 | -f flag must be set |
| gain_winsize | integer | no | no | 4 | Window size of information gain filter in r.change.info |
| gain_thresh | string | no | no | 0.5 | All areas < gain_thresh are omitted from the output maps |

## Source map

- `r.incora.change.py`: `cleanup@137`, `main@149`

## Documentation found in the project

<!-- source: r.incora.change.html -->

## DESCRIPTION

*r.incora.change* runs a change detection based on two input maps and does post processing for incora. The nomenclature is optimized for the incora project. The **-f** flag can be used to to eliminate isolated pixels and edge effects from the change detection product using a mode filter of size window_size.

## EXAMPLE

<div class="code">

    r.incora.change -f input=incora_germany_2019,incora_germany_2020 output_cd=cd_19_20_total output_water=cd_19_20_water output_bu=cd_19_20_built_up output_forest=cd_19_20_forest output_lowveg=cd_19_20_lowvegetation output_bare=cd_19_20_bare_soil output_agr=cd_19_20_agriculture
    # Computes a change map between both classifications, as well as change maps for each class.
    # The resulting change maps will be labelled according to input raster category values, e.g.
    # 1002  Change from 20 to 10
    # 1003  Change from 30 to 10
    # ...

</div>

## SEE ALSO

*[r.sample.category](r.change.stats) (addon), [r.buffer](r.change.info) (addon), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.incora.change.md -->

## DESCRIPTION

*r.incora.change* runs a change detection based on two input maps and
does post processing for incora. The nomenclature is optimized for the
incora project. The **-f** flag can be used to to eliminate isolated
pixels and edge effects from the change detection product using a mode
filter of size window_size.

## EXAMPLE

```sh
r.incora.change -f input=incora_germany_2019,incora_germany_2020 output_cd=cd_19_20_total output_water=cd_19_20_water output_bu=cd_19_20_built_up output_forest=cd_19_20_forest output_lowveg=cd_19_20_lowvegetation output_bare=cd_19_20_bare_soil output_agr=cd_19_20_agriculture
# Computes a change map between both classifications, as well as change maps for each class.
# The resulting change maps will be labelled according to input raster category values, e.g.
# 1002  Change from 20 to 10
# 1003  Change from 30 to 10
# ...
```

## SEE ALSO

*[r.sample.category](r.change.stats) (addon), [r.buffer](r.change.info)
(addon),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

