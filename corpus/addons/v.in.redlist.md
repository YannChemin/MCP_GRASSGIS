# v.in.redlist

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.redlist`
> **Language**: make, python. Entry point: `v.in.redlist.py`.
> **Status**: local source; not necessarily published online.

importing of IUCN Red List Spatial Data

## Interface (from parser directives / C definitions)

Flags:

- `-l` list species in IUCN Red List Spatial Data
- `-s` save species list to a text file

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | name of the IUCN Red List Spatial Data shapefile |
| output |  | no |  |  | name of the imported IUCN Red List Spatial Data |
| species_name |  | no |  |  | name of species which should be imported |
| dir |  | no |  |  | Directory where the species list will be found |

## Source map

- `v.in.redlist.py`: `main@68`

## Documentation found in the project

<!-- source: v.in.redlist.html -->

## DESCRIPTION

*v.in.redlist* imports [IUCN](https://www.iucn.org) [Red List](https://www.iucnredlist.org/) [Spatial Data](https://www.iucnredlist.org/resources/list/spatial-data). This data is by definition in WGS84 geographic coordinates.

By the *-l* flag species in column 'binomial' of the attribute table are listed. The species in column 'binomial' can be exported to a text file by the *-s* flag.

One of the species mentioned by *-l* or *-s* flag has to be specified for importing.

## EXAMPLE

<div class="code">

      # list species in column 'binomial' of the attribute table by -l flag
      v.in.redlist -l input=GYMNOPHIONA.shp

      # export species in column 'binomial' of the attribute table into a text file by -s flag
      v.in.redlist -s input=GYMNOPHIONA.shp dir=C:\data\iucn\GYMNOPHIONA

      # import spatial data for a user defined species
      v.in.redlist input=GYMNOPHIONA.shp /
      output=Scolecomorphus_vittatus species_name=Scolecomorphus vittatus
     

</div>

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## AUTHOR

Helmut Kudrnovsky

<!-- source: v.in.redlist.md -->

## DESCRIPTION

*v.in.redlist* imports [IUCN](https://www.iucn.org) [Red
List](https://www.iucnredlist.org/) [Spatial
Data](https://www.iucnredlist.org/resources/list/spatial-data). This
data is by definition in WGS84 geographic coordinates.

By the *-l* flag species in column 'binomial' of the attribute table are
listed. The species in column 'binomial' can be exported to a text file
by the *-s* flag.

One of the species mentioned by *-l* or *-s* flag has to be specified
for importing.

## EXAMPLE

```sh
  # list species in column 'binomial' of the attribute table by -l flag
  v.in.redlist -l input=GYMNOPHIONA.shp

  # export species in column 'binomial' of the attribute table into a text file by -s flag
  v.in.redlist -s input=GYMNOPHIONA.shp dir=C:\data\iucn\GYMNOPHIONA

  # import spatial data for a user defined species
  v.in.redlist input=GYMNOPHIONA.shp /
  output=Scolecomorphus_vittatus species_name=Scolecomorphus vittatus
 
```

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## AUTHOR

Helmut Kudrnovsky

