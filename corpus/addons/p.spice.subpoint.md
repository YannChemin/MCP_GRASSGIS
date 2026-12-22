# p.spice.subpoint

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.spice.subpoint`
> **Language**: make, python. Entry point: `p.spice.subpoint.py`.
> **Status**: local source; not necessarily published online.

Sub-solar / sub-observer point of a body at a UTC epoch via SPICE.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Print in shell/script style (key=value)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| epoch | string | yes |  |  | UTC epoch (ISO-8601, e.g. 2028-06-01T00:00:00) |
| point | string | no |  | both | Which sub-point(s) to report |
| meta |  | no |  |  | Meta-kernel to load (default: the mapset's configured meta-kernel) |
| target | string | no |  |  | Target body (default: mapset config, e.g. MOON) |
| frame | string | no |  |  | Body-fixed frame (default: mapset config, e.g. MOON_ME) |
| observer | string | no |  |  | Observer body for the sub-observer point (default: mapset config or EARTH) |

## Source map

- `p.spice.subpoint.py`: `main@77`

## Documentation found in the project

<!-- source: p.spice.subpoint.html -->

## DESCRIPTION

*p.spice.subpoint* prints the **sub-solar** and/or **sub-observer** (typically sub-Earth) point of a body at a given UTC epoch, computed with the adopted CSPICE library. It is both a teaching/debugging tool — to inspect the exact geometry a particular time produces — and the shared SPICE backend that *p.illumination.sunfraction* and *p.visibility.earth* call when run with `ephemeris=spice`.

By default the target body, body-fixed frame, observer and meta-kernel are taken from the mapset's SPICE configuration (set with *p.spice.config*); any of them can be overridden on the command line. Longitudes are reported east-positive, in the planetocentric convention of the chosen body-fixed frame.

## PARAMETERS

| Parameter | Type   | Default                  | Description                                    |
|-----------|--------|--------------------------|------------------------------------------------|
| epoch     | string | *required*               | UTC epoch, ISO-8601 (e.g. 2028-06-01T00:00:00) |
| point     | string | both                     | sun, observer, or both                         |
| meta      | file   | mapset config            | Meta-kernel to load                            |
| target    | string | mapset config / MOON     | Target body                                    |
| frame     | string | mapset config / IAU_MOON | Body-fixed frame                               |
| observer  | string | mapset config / EARTH    | Observer body                                  |

## FLAGS

| Flag | Description                             |
|------|-----------------------------------------|
| -g   | Print in shell/script style (key=value) |

## EXAMPLES

<div class="code">

    p.spice.subpoint epoch=2028-06-01T00:00:00
    p.spice.subpoint epoch=2028-06-01T00:00:00 point=sun -g
    p.spice.subpoint epoch=2030-01-01T00:00:00 target=MARS frame=IAU_MARS \
        meta=$HOME/.grass8/p_spice/meta/mars.tm

</div>

## SEE ALSO

*[p.in.spice](p.in.spice.html), [p.spice.config](p.spice.config.html), [p.illumination.sunfraction](p.illumination.sunfraction.html), [p.visibility.earth](p.visibility.earth.html)*

## AUTHOR

Yann Chemin

<!-- source: p.spice.subpoint.md -->

# p.spice.subpoint — Sub-solar / sub-observer point via SPICE

## DESCRIPTION

**p.spice.subpoint** prints the **sub-solar** and/or **sub-observer**
(typically sub-Earth) point of a body at a given UTC epoch, computed with the
adopted CSPICE library. It is both a teaching/debugging tool — to inspect the
exact geometry a particular time produces — and the shared SPICE backend that
*p.illumination.sunfraction* and *p.visibility.earth* call when run with
`ephemeris=spice`.

By default the target body, body-fixed frame, observer and meta-kernel are
taken from the mapset's SPICE configuration (set with *p.spice.config*); any of
them can be overridden on the command line.

Longitudes are reported east-positive, in the planetocentric convention of the
chosen body-fixed frame.

## PARAMETERS

| Parameter | Type | Default | Description |
|---|---|---|---|
| epoch | string | *required* | UTC epoch, ISO-8601 (e.g. `2028-06-01T00:00:00`) |
| point | string | both | `sun`, `observer`, or `both` |
| meta | file | mapset config | Meta-kernel to load |
| target | string | mapset config / MOON | Target body |
| frame | string | mapset config / IAU_MOON | Body-fixed frame |
| observer | string | mapset config / EARTH | Observer body for the sub-observer point |

## FLAGS

| Flag | Description |
|---|---|
| -g | Print in shell/script style (`key=value`) |

## EXAMPLES

### Sub-solar and sub-Earth point of the Moon (using mapset config)
```
p.spice.subpoint epoch=2028-06-01T00:00:00
```

### Script-style output for one epoch
```
p.spice.subpoint epoch=2028-06-01T00:00:00 point=sun -g
```

### Override target/frame without touching the mapset config
```
p.spice.subpoint epoch=2030-01-01T00:00:00 target=MARS frame=IAU_MARS \
    meta=$HOME/.grass8/p_spice/meta/mars.tm
```

## SEE ALSO

*p.in.spice*, *p.spice.config*, *p.illumination.sunfraction*,
*p.visibility.earth*

## AUTHOR

Yann Chemin

