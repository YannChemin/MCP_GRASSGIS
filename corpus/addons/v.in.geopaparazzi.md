# v.in.geopaparazzi

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.geopaparazzi`
> **Language**: make, python. Entry point: `v.in.geopaparazzi.py`.
> **Status**: local source; not necessarily published online.

Imports data from Geopaparazzi database.

## Interface (from parser directives / C definitions)

Flags:

- `-b` Import bookmarks
- `-i` Import images
- `-n` Import notes
- `-t` Import tracks
- `-z` Create a 3D elements (not for bookmarks)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| basename | string | yes |  |  | Base name for output file |

## Source map

- `v.in.geopaparazzi.py`: `returnClear@62`, `returnAll@72`, `checkEle@78`, `checkForm@84`, `returnFormKeys@102`, `returnFormValues@120`, `importGeom@127`, `main@156`

## Documentation found in the project

<!-- source: v.in.geopaparazzi.html -->

## DESCRIPTION

*v.in.geopaparazzi* imports all elements saved into Geopaparazzi. The user can import bookmarks, images (warning for the path to images depends on Android device), notes (one layer for each category) and tracks.

## EXAMPLES

To import all the elements in the Geopaparazzi database, use:

<div class="code">

    v.in.geopaparazzi -bint database=/path/to/geopaparazzi.db base=mydata

</div>

To import only the tracks in 3D format

<div class="code">

    v.in.geopaparazzi -tz database=/path/to/geopaparazzi.db base=track3d

</div>

## REFERENCES

[Geopaparazzi](https://www.geopaparazzi.org/)

[Geopaparazzi Tables schema](http://code.google.com/p/geopaparazzi/wiki/DbTables)

## AUTHOR

Luca Delucchi

<!-- source: v.in.geopaparazzi.md -->

## DESCRIPTION

*v.in.geopaparazzi* imports all elements saved into Geopaparazzi. The
user can import bookmarks, images (warning for the path to images
depends on Android device), notes (one layer for each category) and
tracks.

## EXAMPLES

To import all the elements in the Geopaparazzi database, use:

```sh
v.in.geopaparazzi -bint database=/path/to/geopaparazzi.db base=mydata
```

To import only the tracks in 3D format

```sh
v.in.geopaparazzi -tz database=/path/to/geopaparazzi.db base=track3d
```

## REFERENCES

[Geopaparazzi](https://www.geopaparazzi.org/)

[Geopaparazzi Tables
schema](http://code.google.com/p/geopaparazzi/wiki/DbTables)

## AUTHOR

Luca Delucchi

