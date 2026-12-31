# i.histo.match

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.histo.match`
> **Language**: make, python. Entry point: `i.histo.match.py`.
> **Status**: local source; not necessarily published online.

Calculate histogram matching of several images.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| suffix | string | no |  | match | Suffix for output maps |
| max | integer | no |  | 255 | Number of the maximum value for raster maps |

## Source map

- `i.histo.match.py`: `create_image_histogram_array@74`, `get_cumulative_image_histogram@89`, `get_average_cumulative_image_histogram@130`, `reclassify_image@154`, `main@196`

## Documentation found in the project

<!-- source: i.histo.match.html -->

## DESCRIPTION

*i.histo.match* performs histogram matching on the given input images.

## NOTES

The histogram matching method is based on the method Cumulative Distribution Function (CDF) of two or more histograms. Each value of original CDF is compared with the target histogram in order to obtain the target CDF value closest to the original value.

## EXAMPLE

This example is based the [North Carolina GRASS sample data set](https://grass.osgeo.org/download/sample-data), \[complete GRASS location\].

<div>

``` code
# create the output with histogram matching
i.histo.match input=lsat5_1987_10,lsat7_2000_10

# set grey color to the new maps
r.colors map=lsat5_1987_10.match color=grey
r.colors map=lsat7_2000_10.match color=grey

# visualize and compare the results
```

</div>

##### Original data:

<img src="i_histo_match_original.png" data-border="1" />  

##### Matched data:

<img src="i_histo_match_matched.png" data-border="1" />  

## SEE ALSO

*[i.ortho.photo](https://grass.osgeo.org/grass-stable/manuals/i.ortho.photo.html), [i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html)*

## AUTHORS

Laura Zampa 2004, student of Dipartimento di Informatica e Telecomunicazioni, Facolta' di Ingegneria, University of Trento and ITC-irst, Trento (Italy); original PERL code

Luca Delucchi, Fondazione E. Mach (Italy); implementation with Python / SQLite

Stefan Blumentrath (Norway); current, parallelized implementation with Numpy

<!-- source: i.histo.match.md -->

## DESCRIPTION

*i.histo.match* performs histogram matching on the given input images.

## NOTES

The histogram matching method is based on the method Cumulative
Distribution Function (CDF) of two or more histograms. Each value of
original CDF is compared with the target histogram in order to obtain
the target CDF value closest to the original value.

## EXAMPLE

This example is based the [North Carolina GRASS sample data
set](https://grass.osgeo.org/download/sample-data) (complete GRASS
dataset).

```sh
# create the output with histogram matching
i.histo.match input=lsat5_1987_10,lsat7_2000_10

# set grey color to the new maps
r.colors map=lsat5_1987_10.match color=grey
r.colors map=lsat7_2000_10.match color=grey

# visualize and compare the results
```

### Original data

![i.histo.match original](i_histo_match_original.png)  

### Matched data

![i.histo.match matched](i_histo_match_matched.png)  

## SEE ALSO

*[i.ortho.photo](https://grass.osgeo.org/grass-stable/manuals/i.ortho.photo.html),
[i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html)*

## AUTHORS

Laura Zampa 2004, student of Dipartimento di Informatica e
Telecomunicazioni, Facolta' di Ingegneria, University of Trento and
ITC-irst, Trento (Italy); original PERL code

Luca Delucchi, Fondazione E. Mach (Italy); implementation with Python /
SQLite

Stefan Blumentrath (Norway); current, parallelized implementation with
Numpy

