# r.incora.postproc

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.incora/r.incora.postproc`
> **Language**: make, python. Entry point: `r.incora.postproc.py`.
> **Status**: local source; not necessarily published online.

Postprocesses classification maps containing a mixed pixels class.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| classification |  |  |  |  | Name of classification map with 7 classes |
| elevation |  |  |  |  | Name of digital elevation model |
| coastline |  |  |  |  | Name of binary land/sea raster |
| water |  |  |  |  | Name of water/non-water raster |
| roads |  |  |  |  | Name of roads raster |
| output |  |  |  |  | Name of output classification map with 6 classes |

## Source map

- `r.incora.postproc.py`: `cleanup@69`, `main@77`

## Documentation found in the project

<!-- source: r.incora.postproc.html -->

## DESCRIPTION

*r.incora.postproc* uses post processing to deal with mixed pixels identified in v.incora.training_data. Mixed pixels (class 70) are removed from the map. The gaps are then filled using [r.grow.distance](r.grow.distance).

## EXAMPLE

<div class="code">

    r.incora.postproc classification=classification_map output=classification_map_postproc

</div>

## SEE ALSO

*[v.incora.training_data](v.incora.training_data), [r.grow.distance](r.grow.distance)*

## AUTHORS

Guido Riembauer, [mundialis](https://www.mundialis.de/)

<!-- source: r.incora.postproc.md -->

## DESCRIPTION

*r.incora.postproc* uses post processing to deal with mixed pixels
identified in v.incora.training_data. Mixed pixels (class 70) are
removed from the map. The gaps are then filled using
[r.grow.distance](r.grow.distance).

## EXAMPLE

```sh
r.incora.postproc classification=classification_map output=classification_map_postproc
```

## SEE ALSO

*[v.incora.training_data](v.incora.training_data),
[r.grow.distance](r.grow.distance)*

## AUTHORS

Guido Riembauer, [mundialis](https://www.mundialis.de/)

