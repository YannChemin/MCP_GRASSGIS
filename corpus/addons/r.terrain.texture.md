# r.terrain.texture

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.terrain.texture`
> **Language**: make, python. Entry point: `r.terrain.texture.py`.
> **Status**: local source; not necessarily published online.

Unsupervised nested-means algorithm for terrain classification

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation |  | yes |  |  | Input elevation raster: |
| slope |  | no |  |  | Input slope raster: |
| flat_thres | double | no |  | 1 | Height threshold for pit and peak detection: |
| curv_thres | double | no |  | 0 | Curvature threshold for convexity and concavity detection: |
| filter_size | integer |  |  | 3 | Size of smoothing filter window: |
| counting_size | integer |  |  | 21 | Size of counting window: |
| classes | integer |  |  | 8 | Number of classes in nested terrain classification: |
| texture |  | yes |  |  | Output terrain texture: |
| convexity |  | yes |  |  | Output terrain convexity: |
| concavity |  | yes |  |  | Output terrain concavity: |
| features |  | no |  |  | Output terrain classification: |

## Source map

- `r.terrain.texture.py`: `cleanup@120`, `temp_map@132`, `parse_tiles@141`, `laplacian_matrix@155`, `categories@175`, `colors@218`, `string_to_rules@273`, `classification@284`, `main@315`

## Documentation found in the project

<!-- source: r.terrain.texture.html -->

## DESCRIPTION

*r.terrain.texture* calculates the nested-means terrain classification of Iwahashi and Pike (2007). This classification procedure relies on three surface-form metrics consisting of: (a) terrain surface texture which is represented by the spatial frequency of peaks and pits; (b) surface-form convexity and concavity which are represented by the spatial frequency of convex/concave locations; and (c) slope-gradient which should be supplied by *r.slope.aspect* or *r.param.scale*. These metrics are combined using the mean of each variable as a dividing measure into a 8, 12 or 16 category classification of the topography.

The calculation follows the description in Iwahashi and Pike (2007). Terrain surface texture is calculated by smoothing the input *elevation* using a median filter over a neighborhood specified by the *filter_size* parameter (in pixels). Second, pits and peaks are extracted based on the difference between the smoothed DEM and the original terrain surface. By default the algorithm uses a threshold of 1 (\> 1 m elevation difference) to identify pits and peaks. This threshold is set in the *flat_thres* parameter. The spatial frequency of pits and peaks is then calculated using a Gaussian resampling filter over a neighborhood size specified in the *counting_filter* parameter (default is 21 x 21 pixels, as per Iwahashi and Pike (2007).

Surface-form convexity and concavity are calculated by first using a Laplacian filter approximating the second derivative of elevation to measure surface curvature. The Laplacian filter neighborhood size is set by the *filter_size* parameter (in pixels). This yields positive values in convex-upward areas, and negative values in concave areas, and zero on planar areas. Pixels are identified as either convex or concave when their values exceed the *curv_thres*. Similarly to terrain surface texture, the spatial frequency of these locations is then calculated to yield terrain surface convexity and concavity measures.

Optionally, these surface-form metrics along with slope-gradient can be used to produce a nested-means classification of the topography. Each class is estimated based on whether the pixels values for each variable exceed the mean of that variable. The classification sequence follows:

![Terrain classification flowchart](flowchart.png)

A single iteration of this decision tree is completed for the 8-category classification. However for the 12 category classification, classes 1-4 remain but pixels that otherwise relate to classes 5-8 are passed to a second iteration of the decision tree, except that the mean of the gentler half of the area is used as the decision threshold, to produce 8 additional classes. Similarly for the 16 category classification, pixels that otherwise relate to classes 8-12 are passed onto a third iteration of the decision tree, except that the mean of the gentler quarter of the area is used as the decision threshold. This iterative subdivision of terrain properties acts to progressively partition the terrain into more gentle terrain features.

## NOTES

In the original algorithm description, SRTM data was smoothed using a fixed 3 x 3 size median filter and the spatial frequency of extracted features were measured over a 21 x 21 sized counting window. However, a larger smoothing filter size (~15 x 15) is often required to extract meaningful terrain features from higher resolution topographic data such as derived from LiDAR, and therefore both *filter_size* and *counting_size* parameters were exposed in the GRASS implementation. Further, if a large filter size is used then the counting window size should be increased accordingly.

## EXAMPLE

Here we are going to use the GRASS GIS sample North Carolina data set as a basis to perform a terrain classification. First we set the computational region to the elev_state_500m dem, and then generate shaded relief (for visualization) and slope-gradient maps:

<div class="code">

    g.region raster=elev_state_500m@PERMANENT
    r.relief input=elev_state_500m@PERMANENT output=Hillshade_state_500m altitude=45 azimuth=315
    r.slope.aspect elevation=elev_state_500m@PERMANENT slope=slope_state_500m

</div>

Then we produce the terrain classification:

<div class="code">

    r.terrain.texture elevation=elev_state_500m@PERMANENT slope=slope_state_500m@PERMANENT \
      texture=texture_state_500m convexity=convexity_state_500m concavity=concavity_state_500m \
      features=classification_state_500m

</div>

Terrain surface texture:

![Terrain surface texture result](texture_example.png)

Surface-form convexity:

![Terrain convexity result](convexity_example.png)

8-category terrain classification:

![8-category nested-means classification result](classification_example.png)

## REFERENCES

Iwahashi, J., and Pike, R.J. 2007. Automated classifications of topography from DEMs by an unsupervised nested-means algorithm and a three-part geometric signature. Geomorphology 86, 409-440.

## AUTHOR

Steven Pawley

<!-- source: r.terrain.texture.md -->

## DESCRIPTION

*r.terrain.texture* calculates the nested-means terrain classification
of Iwahashi and Pike (2007). This classification procedure relies on
three surface-form metrics consisting of: (a) terrain surface texture
which is represented by the spatial frequency of peaks and pits; (b)
surface-form convexity and concavity which are represented by the
spatial frequency of convex/concave locations; and (c) slope-gradient
which should be supplied by *r.slope.aspect* or *r.param.scale*. These
metrics are combined using the mean of each variable as a dividing
measure into a 8, 12 or 16 category classification of the topography.

The calculation follows the description in Iwahashi and Pike (2007).
Terrain surface texture is calculated by smoothing the input *elevation*
using a median filter over a neighborhood specified by the
*filter\_size* parameter (in pixels). Second, pits and peaks are
extracted based on the difference between the smoothed DEM and the
original terrain surface. By default the algorithm uses a threshold of 1
(\> 1 m elevation difference) to identify pits and peaks. This threshold
is set in the *flat\_thres* parameter. The spatial frequency of pits and
peaks is then calculated using a Gaussian resampling filter over a
neighborhood size specified in the *counting\_filter* parameter (default
is 21 x 21 pixels, as per Iwahashi and Pike (2007).

Surface-form convexity and concavity are calculated by first using a
Laplacian filter approximating the second derivative of elevation to
measure surface curvature. The Laplacian filter neighborhood size is set
by the *filter\_size* parameter (in pixels). This yields positive values
in convex-upward areas, and negative values in concave areas, and zero
on planar areas. Pixels are identified as either convex or concave when
their values exceed the *curv\_thres*. Similarly to terrain surface
texture, the spatial frequency of these locations is then calculated to
yield terrain surface convexity and concavity measures.

Optionally, these surface-form metrics along with slope-gradient can be
used to produce a nested-means classification of the topography. Each
class is estimated based on whether the pixels values for each variable
exceed the mean of that variable. The classification sequence follows:

![image-alt](flowchart.png)

A single iteration of this decision tree is completed for the 8-category
classification. However for the 12 category classification, classes 1-4
remain but pixels that otherwise relate to classes 5-8 are passed to a
second iteration of the decision tree, except that the mean of the
gentler half of the area is used as the decision threshold, to produce 8
additional classes. Similarly for the 16 category classification, pixels
that otherwise relate to classes 8-12 are passed onto a third iteration
of the decision tree, except that the mean of the gentler quarter of the
area is used as the decision threshold. This iterative subdivision of
terrain properties acts to progressively partition the terrain into more
gentle terrain features.

## NOTES

In the original algorithm description, SRTM data was smoothed using a
fixed 3 x 3 size median filter and the spatial frequency of extracted
features were measured over a 21 x 21 sized counting window. However, a
larger smoothing filter size (\~15 x 15) is often required to extract
meaningful terrain features from higher resolution topographic data such
as derived from LiDAR, and therefore both *filter\_size* and
*counting\_size* parameters were exposed in the GRASS implementation.
Further, if a large filter size is used then the counting window size
should be increased accordingly.

## EXAMPLE

Here we are going to use the GRASS GIS sample North Carolina data set as
a basis to perform a terrain classification. First we set the
computational region to the elev\_state\_500m dem, and then generate
shaded relief (for visualization) and slope-gradient maps:

```sh
g.region raster=elev_state_500m@PERMANENT
r.relief input=elev_state_500m@PERMANENT output=Hillshade_state_500m altitude=45 azimuth=315
r.slope.aspect elevation=elev_state_500m@PERMANENT slope=slope_state_500m
```

Then we produce the terrain classification:

```sh
r.terrain.texture elevation=elev_state_500m@PERMANENT slope=slope_state_500m@PERMANENT \
  texture=texture_state_500m convexity=convexity_state_500m concavity=concavity_state_500m \
  features=classification_state_500m
```

Terrain surface texture:

![image-alt](texture_example.png)

Surface-form convexity:

![image-alt](convexity_example.png)

8-category terrain classification:

![image-alt](classification_example.png)

## REFERENCES

Iwahashi, J., and Pike, R.J. 2007. Automated classifications of
topography from DEMs by an unsupervised nested-means algorithm and a
three-part geometric signature. Geomorphology 86, 409-440.

## AUTHOR

Steven Pawley

