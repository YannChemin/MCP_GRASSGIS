# i.ortho.corona

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/grass-keyhole/grass_addons/i.ortho.corona`
> **Language**: make, python. Entry point: `i.ortho.corona.py`.
> **Status**: local source; not necessarily published online.

Runs steps for i.ortho.photo for KH-4A/B Corona and KH-9 Hexagon scenes

## Interface (from parser directives / C definitions)

Flags:

- `-t` Only run until i.ortho.transform to analyse GCPs - don't run rectification

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| group |  | yes |  |  |  |
| grasspoints |  | yes |  |  | path to GCP file in grass format |
| nw |  | yes |  |  | must be decimal degrees |
| ne |  | yes |  |  | must be decimal degrees |
| sw |  | yes |  |  | must be decimal degrees |
| se |  | yes |  |  | must be decimal degrees |
| proj | string | no |  | +proj=utm +zone=32 +datum=WGS84 +units=m | e.g. +proj=utm +zone=32 +datum=WGS84 +units=m |
| camheading | string | yes |  | forward | camera heading (forward or aft) |
| flightdir | string | yes |  | south | flight direction (north or south) |
| targetdem | string | yes |  |  | Name of DEM in target location/mapset |
| targetlocmapset | string | yes |  |  | target location and mapset in the format location/mapset |
| map_extension | string | no |  | _utm_v1 | extension to be added to the rectified map in the target mapset |
| target_res | string | no |  | 2 | resolution of rectified map (in meters) |
| focal_length | string | no |  | 609.602 | focal length of the camera |
| scan_res | string | no |  | 1432.3507 | scan resolution of films in pixels/cm |
| default_height | string | no |  | 160000 | altitude of the satellite in meters |
| logfile | string | no |  |  | path to store logfile of i.ortho.transform |

## Source map

- `i.ortho.corona.py`: `freeRAM@172`, `getfiducials@199`, `string_refpoints@209`, `main@222`

## Documentation found in the project

<!-- source: i.ortho.corona.html -->

## DESCRIPTION

*i.ortho.corona* runs the required steps from [i.ortho.photo](i.ortho.photo.html) for the orthorectification of KH-4A/B Corona and KH-9 Hexagon scenes.

*i.ortho.corona* requires the image group to be already created. Based on the input parameters it then runs [i.ortho.target](i.ortho.target.html), [i.ortho.elev](i.ortho.elev.html), [i.ortho.camera](i.ortho.camera.html), [i.ortho.position](i.ortho.position.html), [i.ortho.init](i.ortho.init.html), [i.ortho.transform](i.ortho.transform.html), and [i.ortho.rectify](i.ortho.rectify.html). If the **-t** flag is applied, it only outputs the result of [i.ortho.transform](i.ortho.transform.html) and does not continue to run [i.ortho.rectify](i.ortho.rectify.html). If the **logfile** parameter is indicated, the output of [i.ortho.transform -t](i.ortho.tranform.html) will be written to a logfile.

## SEE ALSO

*[i.ortho.photo](i.ortho.photo.html), [i.ortho.target](i.ortho.target.html), [i.ortho.elev](i.ortho.elev.html), [i.ortho.camera](i.ortho.camera.html), [i.ortho.position](i.ortho.position.html), [i.ortho.init](i.ortho.init.html), [i.ortho.transform](i.ortho.transform.html), [i.ortho.rectify](i.ortho.rectify.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

<!-- source: i.ortho.corona.md -->

## DESCRIPTION

*i.ortho.corona* runs the required steps from
[i.ortho.photo](i.ortho.photo.md) for the orthorectification of KH-4A/B
Corona and KH-9 Hexagon scenes.

*i.ortho.corona* requires the image group to be already created. Based
on the input parameters it then runs
[i.ortho.target](i.ortho.target.md), [i.ortho.elev](i.ortho.elev.md),
[i.ortho.camera](i.ortho.camera.md),
[i.ortho.position](i.ortho.position.md),
[i.ortho.init](i.ortho.init.md),
[i.ortho.transform](i.ortho.transform.md), and
[i.ortho.rectify](i.ortho.rectify.md). If the **-t** flag is applied, it
only outputs the result of [i.ortho.transform](i.ortho.transform.md) and
does not continue to run [i.ortho.rectify](i.ortho.rectify.md). If the
**logfile** parameter is indicated, the output of [i.ortho.transform
-t](i.ortho.tranform.md) will be written to a logfile.

## SEE ALSO

*[i.ortho.photo](i.ortho.photo.md), [i.ortho.target](i.ortho.target.md),
[i.ortho.elev](i.ortho.elev.md), [i.ortho.camera](i.ortho.camera.md),
[i.ortho.position](i.ortho.position.md),
[i.ortho.init](i.ortho.init.md),
[i.ortho.transform](i.ortho.transform.md),
[i.ortho.rectify](i.ortho.rectify.md)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

