<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel.mask*** - Creates clouds and shadows masks for Sentinel-2 images.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [cloud detection](keywords.html#cloud%20detection), [shadow](keywords.html#shadow), [reflectance](keywords.html#reflectance)

## SYNOPSIS

<div id="name">

**i.sentinel.mask**  

</div>

**i.sentinel.mask --help**  

<div id="synopsis">

**i.sentinel.mask** \[-**rtsc**\] \[**input_file**=*name*\] \[**blue**=*name*\] \[**green**=*name*\] \[**red**=*name*\] \[**nir**=*name*\] \[**nir8a**=*name*\] \[**swir11**=*name*\] \[**swir12**=*name*\] \[**output**=*name*\] \[**cloud_mask**=*name*\] \[**cloud_raster**=*name*\] \[**shadow_mask**=*name*\] \[**shadow_raster**=*name*\] **cloud_threshold**=*integer* **shadow_threshold**=*integer* \[**sun_position**=*string*\] \[**mtd_file**=*name*\] \[**metadata**=*name*\] \[**scale_fac**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Set computational region to maximum image extent

**-t**  
Do not delete temporary files

**-s**  
Rescale input bands

**-c**  
Compute only the cloud mask

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**input_file**=*name*  
Name of the .txt file with listed input bands

**blue**=*name*  
Input bands

**green**=*name*  
Input bands

**red**=*name*  
Input bands

**nir**=*name*  
Input bands

**nir8a**=*name*  
Input bands

**swir11**=*name*  
Input bands

**swir12**=*name*  
Input bands

**output**=*name*  
Name of output raster cloud and shadow mask

**cloud_mask**=*name*  
Name of output vector cloud mask

**cloud_raster**=*name*  
Name of output raster cloud mask

**shadow_mask**=*name*  
Name of output vector shadow mask

**shadow_raster**=*name*  
Name of output raster shadow mask

**cloud_threshold**=*integer* **\[required\]**  
Threshold for cleaning small areas from cloud mask (in square meters)

Default: *50000*

**shadow_threshold**=*integer* **\[required\]**  
Threshold for cleaning small areas from shadow mask (in square meters)

Default: *10000*

**sun_position**=*string*  
Comma separted pair of values for mean sun zenith and mean sun azimuth as reported in metadata

**mtd_file**=*name*  
Name of the image metadata file (MTD_TL.xml)

**metadata**=*name*  
Name of Sentinel metadata json file

Default is LOCATION/MAPSET/cell_misc/BAND/description.json

Default: *default*

**scale_fac**=*integer*  
Rescale factor

Default: *10000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#north-carolina-example" class="toc">North Carolina example</a>
  - <a href="#indonesia-example" class="toc">Indonesia example</a>
- <a href="#important-notes" class="toc">IMPORTANT NOTES</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#follow-up" class="toc">FOLLOW UP</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel.mask* allows to automatically identify clouds and their shadows in Sentinel-2 images. The algorithm works on reflectance values (Bottom of Atmosphere Reflectance - BOA). Therefore, the atmospheric correction has to be applied to all input bands (see [i.sentinel.preproc](i.sentinel.preproc.html) or [i.atcorr](i.atcorr.html)) (level 1C and 2A).

The following figures show the difference between the standard cloud mask as provided in Sentinel-2 SAFE products and the cloud detection results obtained with *i.sentinel.mask* (shadow detection not activated in this example; see below for an example with cloud and shadow masks):

<table data-cellspacing="2" data-cellpadding="2" width="100%" data-border="0">
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td style="text-align: center;" data-valign="top"><a href="i_sentinel_mask_indonesia_esa_sen2cor.png"><img src="i_sentinel_mask_indonesia_esa_sen2cor.png" style="width:70.0%" /></a><br />
<em>Fig: Official cloud mask (yellow borders) as provided in Sentinel-2 SAFE products<br />
(example: Indonesia)</em></td>
<td style="text-align: center;" data-valign="top"><a href="i_sentinel_mask_indonesia_grass_gis.png"><img src="i_sentinel_mask_indonesia_grass_gis.png" style="width:70.0%" /></a><br />
<em>Fig: Cloud (yellow borders) and shadow (green borders) detection with <em>i.sentinel.mask</em><br />
(example: Indonesia)</em></td>
</tr>
</tbody>
</table>

The implemented procedure consists essentially of an algorithm based on values thresholds, comparisons and calculations between bands which leads to two different rough maps of clouds and shadows. These require further improvements and elaborations (e.g. transformation from raster to vector, cleaning geometries, removing small areas, checking topology, etc.) carried out in the different steps of the procedure.

<table data-cellspacing="2" data-cellpadding="2" width="100%" data-border="0">
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr class="odd">
<td style="text-align: center;" data-valign="bottom"><a href="i_sentinel_mask_GWF.png"><img src="i_sentinel_mask_GWF.png" style="width:100.0%" /></a><br />
<em>Fig: Module General WorkFlow</em></td>
<td style="text-align: center;" data-valign="bottom"><a href="i_sentinel_mask_CD.png"><img src="i_sentinel_mask_CD.png" style="width:100.0%" /></a><br />
<em>Fig: Cloud detection procedure</em></td>
<td style="text-align: center;" data-valign="bottom"><a href="i_sentinel_mask_SD.png"><img src="i_sentinel_mask_SD.png" style="width:100.0%" /></a><br />
<em>Fig: Shadow detection procedure</em></td>
</tr>
</tbody>
</table>

The algorithm has been developed starting from rules found in literature (Parmes et. al 2017) and conveniently refined.

Regarding the detection of shadows, the algorithm has been developed to identify only the shadows of clouds on the ground. Obviously, some misclassifications can occur. Often shadows and water have in fact, similar reflectance values which can lead to erroneous classification of water bodies as shadows. Therefore, in order to increase the accuracy of the final shadow mask, a control check is implemented. Clouds and shadows are spatially intersected in order to remove misclassified areas. This means that all those shadow geometries which do not intersect a cloud geometry are removed.

[<img src="i_sentinel_mask_CS.png" style="width:30.0%" />](i_sentinel_mask_CS.png)  
*Fig: "Cleaning" procedure of the shadow mask*

All necessary input bands (blue, green, red, nir, nir8a, swir11, swir12) must be imported in GRASS and specified one by one or using an input text file. The text file has to be written following the syntax below: *variable=your_map*

<div class="code">

    blue=your_blue_map
    green=your_green_map
    red=your_red_map
    nir=your_nir_map
    nir8a=your_nir8a_map
    swir11=your_swir11_map
    swir12=your_swir12_map

</div>

Tha variables names (blue, green, red, nir, nir8a, swir11, swir12) have to be written precisely like in the example above (e.g. not Blue, nor BLUE but blue), no spaces, empty lines or special characters are permitted.

The final outputs are two different vector maps, one for clouds and one for shadows.

The metadata file (MTD_TL.xml or S2A_OPER_MTD_L1C_TL_MPS\_\_\*.xml) is required only if both masks (cloud and shadow) are computed. The module retrieves from this file the sun azimuth and zenith necessary for the shadow mask cleaning phase *(see the scheme above)*

If flag **-s** is given all selected bands are rescaled using the specified scale factor \[**scale_fac**=*integer*\]. By default the scale factor is set to 10000, the QUANTIFICATION_VALUE from the metadata of Sentinel-2 images.

The module takes the current region settings into accout. To ignore the current region and set it from the whole image, the flag **-r** has to be given.

The module allows to compute only the cloud mask or both cloud and shadow masks. If flag **-c** is given, only the cloud procedure will be performed. The computation of cloud mask is mandatory for shadow mask creation. In fact cloud map is used during the cleaning phase of the shadow mask in order to remove misclassifications.

If the **input_file** is given, the **mtd_file** or **metadata** can also be specified in the this file.

## <span id="examples">EXAMPLES</span>

### <span id="north-carolina-example">North Carolina example</span>

This example illustrates how to run *i.sentinel.mask* for a Sentinel-2A image (S2A_MSIL1C_20180713T155901_N0206_R097_T17SPV_20180713T211059.SAFE) in the North Carolina location.  
Obviously, the image has been imported and atmospheric correction has been performed before running *i.sentinel.mask* .

<div class="code">

    i.sentinel.mask -r input_file=path/input_cloud_mask.txt cloud_mask=cloud \
      shadow_mask=shadow cloud_threshold=25000 shadow_threshold=5000 mtd_file=path/MTD_TL.xml

</div>

The input text file:

<div class="code">

    blue=T17SPV_20180315T160021_B02_cor
    green=T17SPV_20180315T160021_B03_cor
    red=T17SPV_20180315T160021_B04_cor
    swir11=T17SPV_20180315T160021_B11_cor
    nir=T17SPV_20180315T160021_B08_cor
    swir12=T17SPV_20180315T160021_B12_cor
    nir8a=T17SPV_20180315T160021_B8A_cor

</div>

Use **-r** to set the computational region to the maximum image extend.

[<img src="i_sentinel_mask_ES.png" data-border="0" width="1422" height="565" />](i_sentinel_mask_ES.png)  
*Figure1 (left): Sentinel-2A Band 02 - Figure2 (right): Sentinel-2A Band 02 with computed cloud and shadow masks*

### <span id="indonesia-example">Indonesia example</span>

<div class="code">

    # EPSG 32749 (UTM 49S)
    # Scene: S2A_MSIL2A_20200104T024111_N0213_R089_T49MGU_2020010
    i.sentinel.download settings=credentials output=data uuid=f4d51134-c502-488b-8384-9eb0009c7545

    # Mangkawuk area
    g.region n=9870790 s=9855540 w=763950 e=786410 res=10 -p

    # limit import to all bands with 10m and 20m resolution (excluding AOT, WVP, ... bands):
    i.sentinel.import input=data -j pattern='_B((0[2348]_1)|(0[567]|8A|11|12)_2)0m'

    # prepare input file list
    g.list raster pattern="T49*"
    g.list raster pattern="T49*" output=input_cloud_shadow_mask.csv

    # edit input_cloud_shadow_mask.csv, content:
    blue=T49MGU_20200104T024111_B02_10m
    green=T49MGU_20200104T024111_B03_10m
    red=T49MGU_20200104T024111_B04_10m
    nir=T49MGU_20200104T024111_B08_10m
    swir11=T49MGU_20200104T024111_B11_20m
    swir12=T49MGU_20200104T024111_B12_20m
    nir8a=T49MGU_20200104T024111_B8A_20m

    # the default metadata json will be used
    i.sentinel.mask -s input=input_cloud_shadow_mask.csv cloud_mask=cloud_mask \
      cloud_raster=cloud_raster shadow_mask=shadow_mask \
      cloud_threshold=50000 shadow_threshold=40000

</div>

The result is seen in the screenshot above.

## <span id="important-notes">IMPORTANT NOTES</span>

*i.sentinel.mask* works for Sentinel-2 images whose names follow both the New Compact Naming Convention (e.g. S2A_MSIL1C_20170527T102031_N0205_R065_T32TMQ_20170527T102301.SAFE) and the Old format Naming Convention (e.g. S2A_OPER_PRD_MSIL1C_PDMC_20160930T155112_R079_V20160930T095022_20160930T095944.SAFE). Therefore, both the MTD_TL.xml and S2A_OPER_MTD_L1C_TL_MPS\_\_\*.xml file can be provided as input for the computation of shadow mask. Both files can be found in the *GRANULE* folder of the downloaded \*.SAFE product.  
For further information about the naming convention see [ESA Sentinel User Guide](https://sentinel.esa.int/web/sentinel/user-guides/sentinel-2-msi/naming-convention).

## <span id="reference">REFERENCE</span>

Parmes, E.; Rauste, Y.; Molinier, M.; Andersson, K.; Seitsonen, L. 2017: Automatic Cloud and Shadow Detection in Optical Satellite Imagery Without Using Thermal Bands - Application to Suomi NPP VIIRS Images over Fennoscandia. Remote Sens., 9, 806. ([DOI](https://www.mdpi.com/2072-4292/9/8/806))

## <span id="follow-up">FOLLOW UP</span>

- Implement other available algorithm(s) of clouds and shadows detection

## <span id="see-also">SEE ALSO</span>

*[Overview of i.sentinel toolset](i.sentinel.html)*

*[i.sentinel.download](i.sentinel.download.html), [i.sentinel.import](i.sentinel.import.html), [i.sentinel.preproc](i.sentinel.preproc.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [r.external](https://grass.osgeo.org/grass-stable/manuals/r.external.html)*

## <span id="authors">AUTHORS</span>

Roberta Fagandini, GSoC 2018 student  
[Moritz Lennert](https://wiki.osgeo.org/wiki/User:Mlennert)  
[Roberto Marzocchi](https://wiki.osgeo.org/wiki/User:Robertomarzocchi)

## SOURCE CODE

Available at: [i.sentinel.mask source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.sentinel/i.sentinel.mask) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.sentinel/i.sentinel.mask))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
