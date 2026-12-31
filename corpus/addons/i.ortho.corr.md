# i.ortho.corr

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.ortho.corr`
> **Language**: make, python. Entry point: `i.ortho.corr.py`.
> **Status**: local source; not necessarily published online.

Corrects orthophoto taking part of the adjacent orthophotos using a camera angle map.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of input raster map |
| ortho | string | no |  |  | Suffix of ortophoto map, default is .ortho, use None for no suffix |
| ortho | string | no |  |  | Suffix of camera angle map, default is .camera_angle, use None for no suffix |
| name | string | yes |  |  | Name of input vector tiles map create by a list of orthophoto |
| name | string | no |  |  | Name of location's field in the input vector tiles map |
| name | string | no |  |  | Pattern to use if you want exclude some tiles |
| name | string | no |  |  | Name of output raster map |

## Source map

- `i.ortho.corr.py`: `main@87`, `controlPoints@127`, `mapTile@161`, `vector_what@189`, `calcMap@235`

## Documentation found in the project

<!-- source: i.ortho.corr.html -->

## DESCRIPTION

*i.ortho.corr* allows to correct orthophotos using the camera angle map create by *i.ortho.photo*.

It creates a new image by searching further images adjacent to the input image. The output contains part of near images where the camera angle value is optimal.

## NOTES

It requires a tile index to be created containing all the images to be processed (e.g., GDAL's *gdaltindex* can create that):

<div class="code">

    gdaltindex tile.shp $GRASSDATA/$LOCATION/$MAPSET/cellhd/*imagery.ortho

</div>

The *field* option is used for the field's name which contains the path to the file, the default is *location* that it is used by *gdaltindex*. The *exclude* option serves to remove some tiles, for example when having tiles from a different flight, they can be excluded by passing a string or a regular expression.

## EXAMPLES

Create tile index:

<div class="code">

    gdaltindex tile.shp $GRASSDATA/$LOCATION/$MAPSET/cellhd/*imagery.ortho

</div>

Import tile index inside the mapset

<div class="code">

    v.in.ogr dns=tile.shp out=tile_images

</div>

Start *i.ortho.corr* with the default parameters, the output map's name will be `image.ortho_corr`. You can use default parameters if you didn't change the output prefix in i.ortho.photo:

<div class="code">

    i.ortho.corr input=image.ortho tiles=tile_images

</div>

Start *i.ortho.corr* with different parameters

<div class="code">

    i.ortho.corr input=image.photo tiles=tile_images osuffix=.photo csuffix=.camera

</div>

## SEE ALSO

*[i.ortho.photo](https://grass.osgeo.org/grass-stable/manuals/i.ortho.photo.html), [i.ortho.rectify](i.ortho.rectify.html)*

## AUTHOR

Luca Delucchi, Fondazione E. Mach (Italy)

<!-- source: i.ortho.corr.md -->

## DESCRIPTION

*i.ortho.corr* allows to correct orthophotos using the camera angle map
create by *i.ortho.photo*.

It creates a new image by searching further images adjacent to the input
image. The output contains part of near images where the camera angle
value is optimal.

## NOTES

It requires a tile index to be created containing all the images to be
processed (e.g., GDAL's *gdaltindex* can create that):

```sh
gdaltindex tile.shp $GRASSDATA/$LOCATION/$MAPSET/cellhd/*imagery.ortho
```

The *field* option is used for the field's name which contains the path
to the file, the default is *location* that it is used by *gdaltindex*.
The *exclude* option serves to remove some tiles, for example when
having tiles from a different flight, they can be excluded by passing a
string or a regular expression.

## EXAMPLES

Create tile index:

```sh
gdaltindex tile.shp $GRASSDATA/$LOCATION/$MAPSET/cellhd/*imagery.ortho
```

Import tile index inside the mapset

```sh
v.in.ogr dns=tile.shp out=tile_images
```

Start *i.ortho.corr* with the default parameters, the output map's name
will be `image.ortho_corr`. You can use default parameters if you didn't
change the output prefix in i.ortho.photo:

```sh
i.ortho.corr input=image.ortho tiles=tile_images
```

Start *i.ortho.corr* with different parameters

```sh
i.ortho.corr input=image.photo tiles=tile_images osuffix=.photo csuffix=.camera
```

## SEE ALSO

*[i.ortho.photo](https://grass.osgeo.org/grass-stable/manuals/i.ortho.photo.html),
[i.ortho.rectify](https://grass.osgeo.org/grass-stable/manuals/i.ortho.rectify.html)*

## AUTHOR

Luca Delucchi, Fondazione E. Mach (Italy)

