<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.band.library*** - Prints available semantic label information used for multispectral data.

## KEYWORDS

[general](general.html), [imagery](topic_imagery.html), [semantic label](keywords.html#semantic%20label), [image collections](keywords.html#image%20collections)

## SYNOPSIS

<div id="name">

**i.band.library**  

</div>

**i.band.library --help**  

<div id="synopsis">

**i.band.library** \[-**e**\] \[**pattern**=*string*\] \[**operation**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Print extended metadata information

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

**pattern**=*string*  
Semantic label search pattern (examples: L, S2, .\*\_2, S2_1)

**operation**=*string*  
Operation to be performed

Options: *print*

Default: *print*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#band-reference-and-semantic-label-relation" class="toc">Band reference and semantic label relation</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#image-collections" class="toc">Image collections</a>
  - <a href="#band-reference-registry-files" class="toc">Band reference registry files</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#print-all-available-band-references" class="toc">Print all available band references</a>
  - <a href="#filter-band-references-by-a-shortcut" class="toc">Filter band references by a shortcut</a>
  - <a href="#filter-band-references-by-a-regular-expression" class="toc">Filter band references by a regular expression</a>
  - <a href="#print-extended-metadata-for-specified-band-identifier" class="toc">Print extended metadata for specified band identifier</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.band.library* prints available band information of multispectral data defined by GRASS. The following multispectral sensors are supported by default (other band reference registry files can be added, see below):

Generic multispectral system:

- gen_r Visible red
- gen_g Visible green
- gen_b Visible blue
- gen_pan Visible panchromatic
- gen_nir Near infrared

Landsat-5:

- L5_1 Visible (Blue)
- L5_2 Visible (Green)
- L5_3 Visible (Red)
- L5_4 Near-Infrared
- L5_5 Short-wave infrared
- L5_6 Thermal
- L5_7 Short-wave infrared

Landsat-7:

- L7_1 Visible (Blue)
- L7_2 Visible (Green)
- L7_3 Visible (Red)
- L7_4 Near-Infrared
- L7_5 Near-Infrared
- L7_6 Thermal
- L7_7 Mid-Infrared
- L7_8 Panchromatic

Landsat-8:

- L8_1 Visible (Coastal/Aerosol)
- L8_2 Visible (Blue)
- L8_3 Visible (Green)
- L8_4 Visible (Red)
- L8_5 Near-Infrared
- L8_6 SWIR 1
- L8_7 SWIR 2
- L8_8 Panchromatic
- L8_9 Cirrus
- L8_10 TIRS 1
- L8_11 TIRS 1

Sentinel-2:

- S2_1 Visible (Coastal/Aerosol)
- S2_2 Visible (Blue)
- S2_3 Visible (Green)
- S2_4 Visible (Red)
- S2_5 Vegetation Red Edge 1
- S2_6 Vegetation Red Edge 2
- S2_7 Vegetation Red Edge 3
- S2_8 Near-Infrared
- S2_8A Narrow Near-Infrared
- S2_9 Water vapour
- S2_10 SWIR - Cirrus
- S2_11 SWIR 1
- S2_12 SWIR 2

Band references to be printed can be filtered by a search pattern (or fully defined band reference identifier) which can be specified by **pattern** option. For pattern syntax see [Python regular expression operations](https://docs.python.org/3/library/re.html#regular-expression-syntax) documentation. By default, *i.band.library* prints all available band references.

Extended metadata (central wavelength, spatial resolution, etc.) is printed only when the **-e** flag is given.

## <span id="band-reference-and-semantic-label-relation">Band reference and semantic label relation</span>

Band references are a special case (a subset) of semantic labels. Any string can be a semantic label but strings identifying specific remote sensing platform bands (=band references) can have additional metadata managed by *i.band.library*. Specific band reference can be assigned to a raster map as a semantic label by *[r.semantic.label](r.semantic.label.html)* or *[r.support](r.support.html)* modules.

## <span id="notes">NOTES</span>

Semantic label concept is supported by temporal GRASS modules, see *[t.register](t.register.html#support-for-semantic-labels)*, *[t.rast.list](t.rast.list.html#filtering-the-result-by-semantic-label)*, *[t.info](t.info.html#space-time-dataset-with-semantic-labels-assigned)* and *[t.rast.mapcalc](t.rast.mapcalc.html#semantic-label-filtering)* modules for examples.

### <span id="image-collections">Image collections</span>

Image collections are the common data type to reference time series of multi band data. It is used in many frameworks (see [Google Earth Engine API](https://developers.google.com/earth-engine/tutorial_api_04) for example) to address multi spectral satellite images series. GRASS supports a multi-band raster layer approach basically with the imagery group concept (*[i.group](i.group.html)*). A new semantic label concept is designed in order to support image collections in GRASS.

### <span id="band-reference-registry-files">Band reference registry files</span>

Band reference information is stored in JSON files with a pre-defined internal data structure. A minimalistic example is shown below.

<div class="code">

    {
        "Sentinel2": {
            "description": "The Sentinel-2 A/B bands",
            "shortcut": "S2",
            "instruments": "MultiSpectral Instrument (MSI) optical and infrared",
            "launched": "23 June 2015 (A); 07 March 2017 (B)",
            "source": "https://sentinel.esa.int/web/sentinel/missions/sentinel-2",
            "bands": {
                "1": {
                    "Sentinel 2A" : {
                        "central wavelength (nm)": 443.9,
                        "bandwidth (nm)": 27
                    },
                    "Sentinel 2B" : {
                        "central wavelength (nm)": 442.3,
                        "bandwidth (nm)": 45
                    },
                    "spatial resolution (meters)": 60,
                    "tag": "Visible (Coastal/Aerosol)"
                },
                "2": {
                    "Sentinel 2A" : {
                        "central wavelength (nm)": 496.6,
                        "bandwidth (nm)": 98
                    },
                    "Sentinel 2B" : {
                        "central wavelength (nm)": 492.1,
                        "bandwidth (nm)": 98
                    },
                    "spatial resolution (meters)": 10,
                    "tag": "Visible (Blue)"
                }
            }
        }
    }

</div>

Each series starts with an unique identifier ("Sentinel2" in example above). Required attributes are only two: a `shortcut` and `bands`. Note that a *shortcut* must be unique in all band reference registry files. Number of other attributes is not defined or even limited (in example above only `description` and `instruments` attributes are defined). List of bands is defined by a `bands` attribute. Each band is defined by an identifier ("1", "2" in example above). List of attributes describing each band is not pre-defined or limited. In example above each band is described by a `central wavelength (nm)`, `bandwidth (nm)`, and a `tag`.

Band reference identifier defined by **pattern** option is given by a *shortcut* in order to print band reference information for whole series or by specific *shortcut*\_*band* identifier.

System-defined registry files are located in GRASS installation directory (`$GISBASE/etc/i.band.library`). Note that currently *i.band.library* allows managing only system-defined registry files. Support for user-defined registry files is planned to be implemented, see [KNOWN ISSUES](#known-issues) section for details.

## <span id="examples">EXAMPLES</span>

### <span id="print-all-available-band-references">Print all available band references</span>

<div class="code">

    i.band.library

    S2_1 Visible (Coastal/Aerosol)
    S2_2 Visible (Blue)
    ...
    L7_1 Visible (Blue)
    L7_2 Visible (Green)
    ...
    L8_1 Visible (Coastal/Aerosol)
    L8_2 Visible (Blue)
    ...

</div>

The module prints band reference and related tag if defined.

### <span id="filter-band-references-by-a-shortcut">Filter band references by a shortcut</span>

Only band identifiers related to Sentinel-2 satellite will be printed.

<div class="code">

    i.band.library pattern=S2

    S2_1 Visible (Coastal/Aerosol)
    ...
    S2_12 SWIR 2

</div>

### <span id="filter-band-references-by-a-regular-expression">Filter band references by a regular expression</span>

Print all available 2nd bands:

<div class="code">

    i.band.library pattern=.*_2

    S2_2 Visible (Blue)
    L7_2 Visible (Green)
    L8_2 Visible (Blue)
    ...

</div>

### <span id="print-extended-metadata-for-specified-band-identifier">Print extended metadata for specified band identifier</span>

Extended metadata related to the first band of Sentinel-2 satellite will be printed.

<div class="code">

    i.band.library -e pattern=S2_1

    description: The Sentinel-2 A/B bands
    shortcut: S2
    instruments: MultiSpectral Instrument (MSI) optical and infrared
    launched: 23 June 2015 (A); 07 March 2017 (B)
    source: https://sentinel.esa.int/web/sentinel/missions/sentinel-2
        band: 1
            Sentinel 2A:
                    central wavelength (nm): 443.9
                    bandwidth (nm): 27
            Sentinel 2B:
                    central wavelength (nm): 442.3
                    bandwidth (nm): 45
            spatial resolution (meters): 60
            tag: Visible (Coastal/Aerosol)

</div>

## <span id="known-issues">KNOWN ISSUES</span>

*i.band.library* has currently **very limited functionality**. Only system-defined band references are supported. The final implementation will support managing (add, modify, delete) user-defined band references.

Only very limited number of band references is currently defined, namely Sentinel-2, Landsat7, and Landsat8 satellites. This will be improved in the near future.

## <span id="references">REFERENCES</span>

- [Google Earth Engine API](https://developers.google.com/earth-engine/tutorial_api_04)

## <span id="see-also">SEE ALSO</span>

*[r.semantic.label](r.semantic.label.html), [r.info](r.info.html)*

## <span id="authors">AUTHORS</span>

Martin Landa  
Development sponsored by [mundialis GmbH & Co. KG](https://www.mundialis.de/en) (for the [openEO](https://openeo.org) EU H2020 grant 776242)

## SOURCE CODE

Available at: [i.band.library source code](https://github.com/OSGeo/grass/tree/main/scripts/i.band.library) ([history](https://github.com/OSGeo/grass/commits/main/scripts/i.band.library))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
