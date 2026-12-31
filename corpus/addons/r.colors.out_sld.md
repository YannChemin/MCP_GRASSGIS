# r.colors.out_sld

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.colors.out_sld`
> **Language**: make, python. Entry point: `r.colors.out_sld.py`.
> **Status**: local source; not necessarily published online.

Exports the color table associated with a raster map layer in SLD format.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Propagate NULLs

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| style_name |  | no |  | GRASS GIS color table | A name for the style which might be displayed on the server |

## Source map

- `r.colors.out_sld.py`: `set_output_encoding@69`, `main@80`

## Documentation found in the project

<!-- source: r.colors.out_sld.html -->

## DESCRIPTION

The module *r.colors.out_sld* exports the colors of a raster map into the Styled Layer Description (SLD) format according to OGC standard.

For raster maps of type CELL also labels are exported. The export of labels requires that the input map is entirely read and may thus take a bit longer than the export of continuous color rules (ramp).

Only if the flag **n** is given, the NaN values are written into the generated SLD file which leads e.g. in GeoServer to an error when using such SLD.

Currently only SLD v1.0.0 is implemented.

## EXAMPLES

<div class="code">

    # Exporting a color ramp
    r.colors.out_sld map=testmap style_name=Celsius

</div>

## SEE ALSO

[r.colors.out](https://grass.osgeo.org/grass-stable/manuals/r.colors.out.html)

## REFERENCES

<https://www.ogc.org/standard/sld>

## AUTHORS

Hamish Bowman  
Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo, Norway

<!-- source: r.colors.out_sld.md -->

## DESCRIPTION

The module *r.colors.out\_sld* exports the colors of a raster map into
the Styled Layer Description (SLD) format according to OGC standard.

For raster maps of type CELL also labels are exported. The export of
labels requires that the input map is entirely read and may thus take a
bit longer than the export of continuous color rules (ramp).

Only if the flag **n** is given, the NaN values are written into the
generated SLD file which leads e.g. in GeoServer to an error when using
such SLD.

Currently only SLD v1.0.0 is implemented.

## EXAMPLES

```sh
# Exporting a color ramp
r.colors.out_sld map=testmap style_name=Celsius
```

## SEE ALSO

[r.colors.out](https://grass.osgeo.org/grass-stable/manuals/r.colors.out.html)

## REFERENCES

<https://www.ogc.org/standard/sld>

## AUTHORS

Hamish Bowman  
Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo,
Norway

