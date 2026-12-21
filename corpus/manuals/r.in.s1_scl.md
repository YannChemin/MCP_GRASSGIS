<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.s1_scl*** - Downloads successive Sentinel-1 SLC images of one track for temporal coherence mapping.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [imagery](keywords.html#imagery), [SAR](keywords.html#SAR), [radar](keywords.html#radar), [Sentinel-1](keywords.html#Sentinel-1), [SLC](keywords.html#SLC), [download](keywords.html#download), [coherence](keywords.html#coherence)

## SYNOPSIS

<div id="name">

**r.in.s1_scl**  

</div>

**r.in.s1_scl --help**  

<div id="synopsis">

**r.in.s1_scl** \[-**lib**\] \[**bbox**=*west,south,east,north*\[,*west,south,east,north*,...\]\] **start**=*YYYY-MM-DD* **end**=*YYYY-MM-DD* \[**relative_orbit**=*integer*\] \[**direction**=*string*\] \[**platform**=*string*\[,*string*,...\]\] \[**swath**=*string*\[,*string*,...\]\] \[**polarization**=*string*\[,*string*,...\]\] \[**max_gap**=*integer*\] \[**output**=*string*\] \[**output_dir**=*string*\] \[**format**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List the acquisitions of every track and exit

**-i**  
Import the downloaded dates with r.in.s1slc (needs an XY project)

**-b**  
With -i, import every burst whole instead of debursting

Needed by the enhanced spectral diversity of i.sar.coregistration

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

**bbox**=*west,south,east,north\[,*west,south,east,north*,...\]*  
Area of interest in WGS84 longitude/latitude

Default: the current region; required in an unprojected (XY) project

**start**=*YYYY-MM-DD* **\[required\]**  
First acquisition date

**end**=*YYYY-MM-DD* **\[required\]**  
Last acquisition date (included)

**relative_orbit**=*integer*  
Relative orbit (track) to download

Required when several tracks see the area; -l lists them

Options: *1-175*

**direction**=*string*  
Keep only this orbit direction

Options: *ascending, descending*

**platform**=*string\[,*string*,...\]*  
Keep only these satellites (default: all)

Options: *S1A, S1B, S1C, S1D*

**swath**=*string\[,*string*,...\]*  
Sub-swaths to download

Default: the sub-swath covering the area, or all those crossing it, from the burst catalogue

Options: *IW1, IW2, IW3*

**polarization**=*string\[,*string*,...\]*  
Polarizations to download

Options: *VV, VH, HH, HV*

Default: *VV*

**max_gap**=*integer*  
Warn when two successive dates are further apart (days)

A longer gap blurs the date of a harvest in the pair coherence series

Options: *1-1000*

Default: *12*

**output**=*string*  
Prefix of the imported maps and of the default download directory

Maps are named {output}\_{YYYYMMDD}\_{swath}\_{pol}\_i and \_q

Default: *s1*

**output_dir**=*string*  
Download directory (default: \$HOME/RSDATA/S1SLC\_\<output\>)

**format**=*string*  
Format of the -l listing

Options: *plain, csv, json*

Default: *plain*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## DESCRIPTION

*r.in.s1_scl* finds and downloads successive Sentinel-1 IW Single Look Complex (SLC) acquisitions of one track over an area, from the Copernicus Data Space. The result is a stack of dates that *i.sar.temporal_coherence* accepts after import and coregistration, for instance to date the harvest of crop fields by the loss of coherence.

Coherence is only defined between images seen in the same geometry. The module therefore keeps the dates of one relative orbit, and stops with the list of tracks when several see the area: choose one with **relative_orbit**. The **-l** flag lists every acquisition, track by track, with the gap in days to the previous usable date (**format** gives plain, csv or json).

A date is usable when one product covers the whole area. Products that cover part of it, such as the neighbouring slice of the same pass, are left out with a warning when they leave a date without a product.

Only what the import needs is downloaded: the manifest, and the measurement, annotation, calibration and noise files of the selected sub-swaths and polarizations. This is about a sixth of a product of 8 GB for one sub-swath and one polarization. Without **swath**, the burst catalogue tells which sub-swath covers the area (or, if none does alone, all those crossing it).

Files are saved as *.SAFE* directories in **output_dir**, which *r.in.s1slc* reads directly. Downloads resume where they stopped, files that are complete are not downloaded again, and each new data file is checked against the MD5 of the manifest. The list of dates is written to *stack.csv*, with the gap to the previous date.

With **-i**, each date is imported with *r.in.s1slc* as complex maps named \*{output}*{YYYYMMDD}*{swath}\_{pol}\_i\* and \*\_q*. Images already imported are left alone. The import needs an unprojected (XY) project, and then **bbox**. The **-b** flag imports the bursts whole, as needed by the enhanced spectral diversity of* i.sar.coregistration*; without it the bursts are merged, as* i.sar.temporal_coherence\* expects its input.

## NOTES

A free Copernicus Data Space account is needed to download; the search and **-l** need none. The account is read from the environment variables `CDSE_USER` and `CDSE_PASSWORD`, or from *~/.netrc*:

``` text
machine identity.dataspace.copernicus.eu login USER password PASSWORD
```

The password is never an option, so it does not enter the map history, and the access token is sent to the Data Space hosts only.

*i.sar.temporal_coherence* needs at least 3 dates. Short, regular gaps date a harvest better: the date of a loss of coherence is known only to the length of the pair that shows it. **max_gap** (12 days by default) warns of longer gaps. A loss of coherence can also come from rain, wind or growth between the dates, so compare a field with its neighbours.

The satellites of the constellation share the relative orbits, and are mixed by default, as this shortens the gaps; **platform** restricts the choice. The module cannot tell whether a satellite was still being moved to its reference orbit: in its first months, check the baselines of the interferograms before relying on it.

## EXAMPLES

List the acquisitions over an area, then download one track:

<div id="cb2" class="sourceCode">

``` sourceCode
r.in.s1_scl -l start=2026-06-01 end=2026-08-31 bbox=2.30,48.60,2.45,48.70

r.in.s1_scl start=2026-06-01 end=2026-08-31 bbox=2.30,48.60,2.45,48.70 \
    relative_orbit=59 polarization=VV output=beauce
```

</div>

Download and import for the temporal coherence:

<div id="cb3" class="sourceCode">

``` sourceCode
grass -c XY $HOME/grassdata/s1_beauce -e
grass $HOME/grassdata/s1_beauce/PERMANENT --exec \
    r.in.s1_scl -i start=2026-06-01 end=2026-08-31 \
    bbox=2.30,48.60,2.45,48.70 relative_orbit=59 output=s1
```

</div>

Then coregister every date on the first one with *i.sar.coregistration* and give the results to *i.sar.temporal_coherence*.

## SEE ALSO

*[i.sar.coregistration](i.sar.coregistration.html), [i.sar.interferometry](i.sar.interferometry.html), [i.sar.temporal_coherence](i.sar.temporal_coherence.html), [r.in.s1slc](r.in.s1slc.html), [r.in.sentinel](r.in.sentinel.html)*

## AUTHORS

Yann Chemin

## SOURCE CODE

Available at: [r.in.s1_scl source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.s1_scl) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.s1_scl))

Latest change: Wednesday Dec 02 17:44:18 2026 in commit: 6a4debbab514a7923152779bdd096f6d25acc41e

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
