# p.specpix

> **Provenance**: Planetary-dev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/Planetary-dev/planetary/p.specpix`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Maps pixel DN values into ISIS3/PDS special pixel classes: 

**Label**: Classify pixels into ISIS3 special pixel categories.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| null_min |  |  |  | 0 | NULL minimum DN |
| null_max |  |  |  | 0 | NULL maximum DN |
| lrs_min |  |  |  | 1 | LRS minimum DN |
| lrs_max |  |  |  | 1 | LRS maximum DN |
| lis_min |  |  |  | 2 | LIS minimum DN |
| lis_max |  |  |  | 2 | LIS maximum DN |
| his_min |  |  |  | 65534 | HIS minimum DN |
| his_max |  |  |  | 65534 | HIS maximum DN |
| hrs_min |  |  |  | 65535 | HRS minimum DN |
| hrs_max |  |  |  | 65535 | HRS maximum DN |

## Source map

- `main.c`: `main@32`

## Documentation found in the project

<!-- source: p.specpix.md -->

## DESCRIPTION

*p.specpix* identifies and replaces special pixel values in a
calibrated planetary raster. ISIS3-derived products may contain
reserved DN values that encode instrument/processing status rather than
physical measurements. These values must be removed before scientific
analysis.

Special pixel types handled:

| Type | ISIS3 name | Typical DN (uint16) |
|---|---|---|
| NULL | Isis::Null | 0 |
| LRS | Low Representation Saturation | 1 |
| LIS | Low Instrument Saturation | 2 |
| HRS | High Representation Saturation | 65534 |
| HIS | High Instrument Saturation | 65535 |

Replacement options: GRASS NULL (default), local neighbourhood mean,
or a fixed user-specified DN.

## EXAMPLES

Replace all special pixels with GRASS NULL:

```sh
p.specpix input=crism_raw output=crism_clean
```

Replace with neighbourhood mean (3×3 window):

```sh
p.specpix input=crism_raw output=crism_clean method=mean size=3
```

## REFERENCES

- ISIS3 Special Pixels. USGS Astrogeology Science Center.
  <https://isis.astrogeology.usgs.gov/Object/Developer/class_isis_1_1_special_pixel.html>

## NOTES

Special-pixel DN thresholds are read from the map's history metadata when populated by *p.in.isis*, and otherwise default to the ISIS3 standard values for uint16 data. For float-valued calibrated products (post-radiometric correction) only the NULL mask is relevant; LRS/LIS/HRS/HIS encoding does not survive the float conversion.

## SEE ALSO

*[p.in.isis](p.in.isis.md),
[r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html)*

## AUTHOR

Yann Chemin

