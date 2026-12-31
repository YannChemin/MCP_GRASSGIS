# i.gcp

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.gcp`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Target coordinates to add

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| status |  |  |  | use | Status for new ground control points |
| point |  |  |  |  | Point number(s) to manage |

## Source map

- `main.c`: `main@33`
- `points.c`: `I_read_control_points@12`, `backup_point_file@43`, `restore_backup_point_file@61`, `list_backup_point_file@75`, `remove_backup_point_file@100`, `find_point_file@109`, `remove_point_file@114`, `create_point_file@123`, `list_points@139`

## Documentation found in the project

<!-- source: i.gcp.html -->

## DESCRIPTION

*i.gcp* manages Ground Control Points (GCPs) non-interactively.

## NOTES

Unlike *g.gui.gcp*, *i.gcp* can be invoked from the command line or scripts to manage GCPs. It is recommended to create a backup copy of the original POINTS file using **-b** before making changes to the file. The backup POINTS file (POINTS_BAK) can be restored using **-r** or removed later using **-B**. GCPs in the backup POINTS file can be listed using **-L**.

## EXAMPLES

List all GCPs in group "sar":

<div class="code">

    i.gcp -l group=sar

</div>

Create a backup copy of the current POINTS file:

<div class="code">

    i.gcp -b group=sar

</div>

Clear all GCPs first by removing the POINTS file:

<div class="code">

    i.gcp -c group=sar

</div>

Add new GCPs at the bottom-left and top-right corners of the satellite imagery:

<div class="code">

    i.gcp group=sar image_coordinates=0,0,31996,32239 target_coordinates=493920,3880490,529470,3916310

</div>

Add another GCP that will be ignored for now and list all GCPs:

<div class="code">

    i.gcp -l group=sar image_coordinates=100,100 target_coordinates=500000,4000000 status=ignore

</div>

Use the GCP just added and list all:

<div class="code">

    i.gcp -u -l group=sar point=3

</div>

Delete point 1:

<div class="code">

    i.gcp -d -l group=sar point=1

</div>

Ignore points 1-2:

<div class="code">

    i.gcp -i -l group=sar point=1-2

</div>

List GCPs in the backup POINTS file:

<div class="code">

    i.gcp -L group=sar

</div>

Restore the backup POINTS file:

<div class="code">

    i.gcp -r group=sar

</div>

Remove the backup POINTS file:

<div class="code">

    i.gcp -B group=sar

</div>

## SEE ALSO

The GRASS 4 *[Image Processing manual](https://grass.osgeo.org/gdp/imagery/grass4_image_processing.pdf)*

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html), [i.target](https://grass.osgeo.org/grass-stable/manuals/i.target.html), [i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html), [i.points.auto](i.points.auto.html), [Ground Control Points Manager](https://grass.osgeo.org/grass-stable/manuals/wxGUI.gcp.html)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail%20com)

<!-- source: i.gcp.md -->

## DESCRIPTION

*i.gcp* manages Ground Control Points (GCPs) non-interactively.

## NOTES

Unlike *g.gui.gcp*, *i.gcp* can be invoked from the command line or
scripts to manage GCPs. It is recommended to create a backup copy of the
original POINTS file using **-b** before making changes to the file. The
backup POINTS file (POINTS\_BAK) can be restored using **-r** or removed
later using **-B**. GCPs in the backup POINTS file can be listed using
**-L**.

## EXAMPLES

List all GCPs in group "sar":

```sh
i.gcp -l group=sar
```

Create a backup copy of the current POINTS file:

```sh
i.gcp -b group=sar
```

Clear all GCPs first by removing the POINTS file:

```sh
i.gcp -c group=sar
```

Add new GCPs at the bottom-left and top-right corners of the satellite
imagery:

```sh
i.gcp group=sar image_coordinates=0,0,31996,32239 target_coordinates=493920,3880490,529470,3916310
```

Add another GCP that will be ignored for now and list all GCPs:

```sh
i.gcp -l group=sar image_coordinates=100,100 target_coordinates=500000,4000000 status=ignore
```

Use the GCP just added and list all:

```sh
i.gcp -u -l group=sar point=3
```

Delete point 1:

```sh
i.gcp -d -l group=sar point=1
```

Ignore points 1-2:

```sh
i.gcp -i -l group=sar point=1-2
```

List GCPs in the backup POINTS file:

```sh
i.gcp -L group=sar
```

Restore the backup POINTS file:

```sh
i.gcp -r group=sar
```

Remove the backup POINTS file:

```sh
i.gcp -B group=sar
```

## SEE ALSO

The GRASS 4 *[Image Processing
manual](https://grass.osgeo.org/gdp/imagery/grass4_image_processing.pdf)*

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html),
[i.target](https://grass.osgeo.org/grass-stable/manuals/i.target.html),
[i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html),
[i.points.auto](i.points.auto.md), [Ground Control Points
Manager](https://grass.osgeo.org/grass-stable/manuals/wxGUI.gcp.html)*

## AUTHOR

[Huidae Cho](mailto:grass4u@gmail-com)

