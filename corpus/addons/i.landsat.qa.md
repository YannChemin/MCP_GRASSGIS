# i.landsat.qa

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.landsat/i.landsat.qa`
> **Language**: make, python. Entry point: `i.landsat.qa.py`.
> **Status**: local source; not necessarily published online.

Reclassifies Landsat QA band according to acceptable pixel quality as defined by the user.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dataset | string | no |  | landsat_ot_c2_l2 | Landsat dataset to search for |
| designated_fill |  | no | No |  | Unacceptable conditions for Designated Fill |
| cloud |  | no | No |  | Unacceptable conditions for Clouds |
| cloud_confidence |  | no | yes |  | Unacceptable conditions for Cloud confidence |
| cloud_shadow_confidence |  | no | yes |  | Unacceptable conditions for Cloud Shaddow Confidence |
| snow_ice_confidence |  | no | yes |  | Unacceptable conditions for Snow/Ice Confidence |
| cirrus_confidence |  | no | yes |  | Unacceptable conditions for Cirrus Confidence |
| dilated_cloud |  | no | No |  | Unacceptable conditions for Pixels with Dilated Clouds (only collection 2) |
| snow |  | no | No |  | Unacceptable conditions for Snow Pixels (only collection 2) |
| clear |  | no | No |  | Unacceptable conditions for Clear Pixels (only collection 2) |
| water |  | no |  |  | Unacceptable conditions for Water Pixels (only collection 2) |
| terrain_occlusion |  | no | No |  | Unacceptable conditions for Terrain Occlusion / Dropped Pixels (only collection 1) |
| radiometric_saturation |  | no | yes |  | Unacceptable conditions for Radiometric Saturation (only collection 1) |

## Source map

- `i.landsat.qa.py`: `check_user_input@160`, `main@195`

## Documentation found in the project

<!-- source: i.landsat.qa.html -->

## DESCRIPTION

Removing unreliable pixels is a fundamental and one of the first steps in remote sensing. Landsat imagery provides a Quality Assessment (QA) band which can be used for this purpose.

The *i.landsat.qa* module generates reclassification rule files which can be used in [r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html) for filtering the QA band according to pixel quality characteristics the user defines as unacceptable. It works with both Collection 1 and Collection 2 data from Landsat 8 OLI/TIRS, 4-7 TM/ETM+. The **dataset** the QA band belongs to is specified like in [i.landsat.download](i.landsat.download.html).

Values defined as unacceptable for a given condition will be set to NULL in the output raster map. All other values will be set to 1.

The Quality Assessment (QA) band from Landsat contains 16bit integer values that represent "bit-packed combinations of surface, atmosphere, and sensor conditions that can affect the overall usefulness of a given pixel".  

The following quality relevant conditions are represented as "single bits" in the Landsat QA band:

|                                    |            |
|------------------------------------|------------|
| Condition                          | Collection |
| Designated Fill                    | 1,2        |
| Dilated Cloud                      | 2          |
| Terrain Occlusion / Dropped Pixels | 1          |
| Cloud                              | 1,2        |
| Cirrus                             | 2          |
| Cloud Shadow                       | 2          |
| Snow                               | 2          |
| Clear                              | 2          |
| Water                              | 2          |

Possible choices for the "single bits" are:

|       |                               |                    |
|-------|-------------------------------|--------------------|
| Value | Description                   | Bit representation |
| No    | This condition does not exist | 0                  |
| Yes   | This condition exists         | 1                  |

The following quality relevant conditions are represented as "double bits" in the Landsat QA band:

|                         |            |
|-------------------------|------------|
| Condition               | Collection |
| Radiometric saturation  | 2          |
| Cloud Confidence        | 1,2        |
| Cloud Shadow Confidence | 1,2        |
| Snow/Ice Confidence     | 1,2        |
| Cirrus Confidence       | 1,2        |

Possible choices for the "double bits" are:

|                |                                                                                         |                    |
|----------------|-----------------------------------------------------------------------------------------|--------------------|
| Value          | Description                                                                             | Bit representation |
| Not Determined | Algorithm did not determine the status of this condition                                | 00                 |
| Low            | Algorithm has low to no confidence that this condition exists (0-33 percent confidence) | 01                 |
| Medium         | Algorithm has medium confidence that this condition exists (34-66 percent confidence)   | 10                 |
| High           | Algorithm has high confidence that this condition exists (67-100 percent confidence)    | 11                 |

## NOTES

The Landsat Quality Assessment band is an artificial band which represents an analysis based on [defined algorithms](https://landsat.usgs.gov/documents/LDCM_CVT_ADD.pdf). The USGS provides the users with the following note on how the QA band should be used:

"Rigorous science applications seeking to optimize the value of pixels used in a study will find QA bits useful as a first level indicator of certain conditions. Otherwise, users are advised that this file contains information that can be easily misinterpreted and it is not recommended for general use."

## EXAMPLE

<div class="code">

    # Create a cloud mask:
    i.landsat.qa --overwrite --verbose cloud_confidence="Medium,High" \
        dataset="landsat_ot_c2_l2" \
        output=./Cloud_Mask_rules.txt
    r.reclass input=LC81980182015183LGN00_BQA \
        output=LC81980182015183LGN00_Cloud_Mask rules=./Cloud_Mask_rules.txt

    # Create a water mask (only available for collection 2):
    i.landsat.qa --overwrite --verbose water="Yes" \
        dataset="landsat_ot_c2_l2" \
        output=./Water_Mask_rules.txt
    r.reclass input=LC81980182015183LGN00_BQA \
        output=LC81980182015183LGN00_Water_Mask rules=./Water_Mask_rules.txt

</div>

## SEE ALSO

*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html), [i.modis.qc](i.modis.qc.html), [r.bitpattern](r.bitpattern.html), [i.landsat](i.landsat.html) [i.landsat8.swlst](i.landsat8.swlst.html)*

## REFERENCES

*[Landsat Collection 1 Level 1 Quality Assessment bands](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-collection-1-level-1-quality-assessment-band) [Landsat Collection 2 Level 1 Quality Assessment bands](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-collection-2-quality-assessment-bands)*

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo (Norway)

<!-- source: i.landsat.qa.md -->

## DESCRIPTION

Removing unreliable pixels is a fundamental and one of the first steps
in remote sensing. Landsat imagery provides a Quality Assessment (QA)
band which can be used for this purpose.

The *i.landsat.qa* module generates reclassification rule files which
can be used in
[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)
for filtering the QA band according to pixel quality characteristics the
user defines as unacceptable. It works with both Collection 1 and
Collection 2 data from Landsat 8 OLI/TIRS, 4-7 TM/ETM+. The **dataset**
the QA band belongs to is specified like in
[i.landsat.download](i.landsat.download.md).

Values defined as unacceptable for a given condition will be set to NULL
in the output raster map. All other values will be set to 1.

The Quality Assessment (QA) band from Landsat contains 16bit integer
values that represent "bit-packed combinations of surface, atmosphere,
and sensor conditions that can affect the overall usefulness of a given
pixel".  

The following quality relevant conditions are represented as "single
bits" in the Landsat QA band:

|                                    |            |
| ---------------------------------- | ---------- |
| Condition                          | Collection |
| Designated Fill                    | 1,2        |
| Dilated Cloud                      | 2          |
| Terrain Occlusion / Dropped Pixels | 1          |
| Cloud                              | 1,2        |
| Cirrus                             | 2          |
| Cloud Shadow                       | 2          |
| Snow                               | 2          |
| Clear                              | 2          |
| Water                              | 2          |

Possible choices for the "single bits" are:

|       |                               |                    |
| ----- | ----------------------------- | ------------------ |
| Value | Description                   | Bit representation |
| No    | This condition does not exist | 0                  |
| Yes   | This condition exists         | 1                  |

The following quality relevant conditions are represented as "double
bits" in the Landsat QA band:

|                         |            |
| ----------------------- | ---------- |
| Condition               | Collection |
| Radiometric saturation  | 2          |
| Cloud Confidence        | 1,2        |
| Cloud Shadow Confidence | 1,2        |
| Snow/Ice Confidence     | 1,2        |
| Cirrus Confidence       | 1,2        |

Possible choices for the "double bits" are:

|                |                                                                                         |                    |
| -------------- | --------------------------------------------------------------------------------------- | ------------------ |
| Value          | Description                                                                             | Bit representation |
| Not Determined | Algorithm did not determine the status of this condition                                | 00                 |
| Low            | Algorithm has low to no confidence that this condition exists (0-33 percent confidence) | 01                 |
| Medium         | Algorithm has medium confidence that this condition exists (34-66 percent confidence)   | 10                 |
| High           | Algorithm has high confidence that this condition exists (67-100 percent confidence)    | 11                 |

## NOTES

The Landsat Quality Assessment band is an artificial band which
represents an analysis based on [defined
algorithms](https://landsat.usgs.gov/documents/LDCM_CVT_ADD.pdf). The
USGS provides the users with the following note on how the QA band
should be used:

"Rigorous science applications seeking to optimize the value of pixels
used in a study will find QA bits useful as a first level indicator of
certain conditions. Otherwise, users are advised that this file contains
information that can be easily misinterpreted and it is not recommended
for general use."

## EXAMPLE

```sh
# Create a cloud mask:
i.landsat.qa --overwrite --verbose cloud_confidence="Medium,High" \
    dataset="landsat_ot_c2_l2" \
    output=./Cloud_Mask_rules.txt
r.reclass input=LC81980182015183LGN00_BQA \
    output=LC81980182015183LGN00_Cloud_Mask rules=./Cloud_Mask_rules.txt

# Create a water mask (only available for collection 2):
i.landsat.qa --overwrite --verbose water="Yes" \
    dataset="landsat_ot_c2_l2" \
    output=./Water_Mask_rules.txt
r.reclass input=LC81980182015183LGN00_BQA \
    output=LC81980182015183LGN00_Water_Mask rules=./Water_Mask_rules.txt

```

## SEE ALSO

*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html),
[i.modis.qc](i.modis.qc.md), [r.bitpattern](r.bitpattern.md),
[i.landsat](i.landsat.md) [i.landsat8.swlst](i.landsat8.swlst.md)*

## REFERENCES

*[Landsat Collection 1 Level 1 Quality Assessment
bands](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-collection-1-level-1-quality-assessment-band)
[Landsat Collection 2 Level 1 Quality Assessment
bands](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-collection-2-quality-assessment-bands)*

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo
(Norway)

