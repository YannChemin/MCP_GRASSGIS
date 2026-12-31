# r.threshold

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.threshold`
> **Language**: make, python. Entry point: `r.threshold.py`.
> **Status**: local source; not necessarily published online.

Find optimal threshold for stream extraction

## Interface (from parser directives / C definitions)

Flags:

- `-g` Print the threshold value in shell script style

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| acc | string | yes |  |  | Name of accumulation raster map |

## Source map

- `r.threshold.py`: `main@49`

## Documentation found in the project

<!-- source: r.threshold.html -->

## DESCRIPTION

*r.threshold* finds optimal threshold for stream extraction.

## NOTES

The module finds a first tentative value of upslope area to be used as input to extract the river network using *r.stream.extract* or *r.watershed*. Real streams depend on many factors, such as rainfall, infiltration rate, geology, climate etc. i.e. the same topography in different parts of the world yields different real stream networks. This approach provides a best guess about what makes sense when looking only at the DEM.

## EXAMPLE

<div class="code">

    r.threshold acc=accumulation_map

</div>

## SEE ALSO

*[r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## AUTHOR

Margherita Di Leo (dileomargherita AT gmail DOT com)

<!-- source: r.threshold.md -->

## DESCRIPTION

*r.threshold* finds optimal threshold for stream extraction.

## NOTES

The module finds a first tentative value of upslope area to be used as
input to extract the river network using *r.stream.extract* or
*r.watershed*. Real streams depend on many factors, such as rainfall,
infiltration rate, geology, climate etc. i.e. the same topography in
different parts of the world yields different real stream networks. This
approach provides a best guess about what makes sense when looking only
at the DEM.

## EXAMPLE

```sh
r.threshold acc=accumulation_map
```

## SEE ALSO

*[r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html),
[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## AUTHOR

Margherita Di Leo (dileomargherita AT gmail DOT com)

