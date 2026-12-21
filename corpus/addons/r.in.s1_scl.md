# r.in.s1_scl

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.s1_scl`
> **Language**: make, python. Entry point: `r.in.s1_scl.py`.
> **Status**: local source; not necessarily published online.

Downloads successive Sentinel-1 SLC images of one track for temporal coherence mapping.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List the acquisitions of every track and exit
- `-i` Import the downloaded dates with r.in.s1slc (needs an XY project)
- `-b` Needed by the enhanced spectral diversity of i.sar.coregistration

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| west,south,east,north | double | no | yes |  | Default: the current region; required in an unprojected (XY) project |
| YYYY-MM-DD | string | yes |  |  | First acquisition date |
| YYYY-MM-DD | string | yes |  |  | Last acquisition date (included) |
| relative_orbit | integer | no |  |  | Required when several tracks see the area; -l lists them |
| direction | string | no |  |  | Keep only this orbit direction |
| platform | string | no | yes |  | Keep only these satellites (default: all) |
| swath | string | no | yes |  | Default: the sub-swath covering the area, or all those crossing it, from the burst catalogue |
| polarization | string | no | yes | VV | Polarizations to download |
| max_gap | integer | no |  | 12 | A longer gap blurs the date of a harvest in the pair coherence series |
| output | string | no |  | s1 | Maps are named {output}_{YYYYMMDD}_{swath}_{pol}_i and _q |
| output_dir | string | no |  |  | Download directory (default: $HOME/RSDATA/S1SLC_<output>) |
| format | string | no |  | plain | Format of the -l listing |

## Source map

- `r.in.s1_scl.py`: `parse_bbox@201`, `wkt@229`, `inside@235`, `covers@245`, `outer_rings@256`, `get_json@267`, `query@284`, `search@297`, `tracks@328`, `stack@336`, `gaps@347`, `choose_swaths@353`, `listing@383`, `track_summary@425`, `trusted@448`, `credentials@492`, `node_url@512`, `children@519`, `wanted_files@528`, `manifest_checksums@558`, `md5@576`, `fetch@584`, `download@630`, `write_stack@684`, `imported@717`, `import_dates@727`, `parse_date@761`, `main@768`
- `tests/r_in_s1_scl_test.py`: `mod@27`, `product@43`, `test_covers@57`, `test_stack_one_product_per_date@64`, `test_tracks_split_by_orbit_and_direction@72`, `test_listing_formats@77`, `test_search_keeps_newest_version@86`, `test_choose_swaths@107`, `test_credentials@126`, `test_token_hosts@138`, `safe_files@183`, `server@203`, `run@215`, `test_download_only_selected_files@220`, `test_download_resumes_and_skips@226`, `test_wrong_checksum_is_fatal@238`, `test_missing_polarization_is_fatal@245`

## Documentation found in the project

<!-- source: r.in.s1_scl.html -->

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

<!-- source: r.in.s1_scl.md -->

## DESCRIPTION

*r.in.s1_scl* finds and downloads successive Sentinel-1 IW Single Look
Complex (SLC) acquisitions of one track over an area, from the Copernicus
Data Space. The result is a stack of dates that
*i.sar.temporal_coherence* accepts after import and coregistration, for
instance to date the harvest of crop fields by the loss of coherence.

Coherence is only defined between images seen in the same geometry. The
module therefore keeps the dates of one relative orbit, and stops with the
list of tracks when several see the area: choose one with
**relative_orbit**. The **-l** flag lists every acquisition, track by track,
with the gap in days to the previous usable date (**format** gives plain,
csv or json).

A date is usable when one product covers the whole area. Products that cover
part of it, such as the neighbouring slice of the same pass, are left out
with a warning when they leave a date without a product.

Only what the import needs is downloaded: the manifest, and the measurement,
annotation, calibration and noise files of the selected sub-swaths and
polarizations. This is about a sixth of a product of 8 GB for one sub-swath
and one polarization. Without **swath**, the burst catalogue tells which
sub-swath covers the area (or, if none does alone, all those crossing it).

Files are saved as *.SAFE* directories in **output_dir**, which
*r.in.s1slc* reads directly. Downloads resume where they stopped, files that
are complete are not downloaded again, and each new data file is checked
against the MD5 of the manifest. The list of dates is written to
*stack.csv*, with the gap to the previous date.

With **-i**, each date is imported with *r.in.s1slc* as complex maps named
*{output}_{YYYYMMDD}_{swath}_{pol}_i* and *_q*. Images already imported are
left alone. The import needs an unprojected (XY) project, and then
**bbox**. The **-b** flag imports the bursts whole, as needed by the
enhanced spectral diversity of *i.sar.coregistration*; without it the bursts
are merged, as *i.sar.temporal_coherence* expects its input.

## NOTES

A free Copernicus Data Space account is needed to download; the search and
**-l** need none. The account is read from the environment variables
`CDSE_USER` and `CDSE_PASSWORD`, or from *~/.netrc*:

```text
machine identity.dataspace.copernicus.eu login USER password PASSWORD
```

The password is never an option, so it does not enter the map history, and
the access token is sent to the Data Space hosts only.

*i.sar.temporal_coherence* needs at least 3 dates. Short, regular gaps date a
harvest better: the date of a loss of coherence is known only to the length
of the pair that shows it. **max_gap** (12 days by default) warns of longer
gaps. A loss of coherence can also come from rain, wind or growth between
the dates, so compare a field with its neighbours.

The satellites of the constellation share the relative orbits, and are mixed
by default, as this shortens the gaps; **platform** restricts the choice.
The module cannot tell whether a satellite was still being moved to its
reference orbit: in its first months, check the baselines of the
interferograms before relying on it.

## EXAMPLES

List the acquisitions over an area, then download one track:

```sh
r.in.s1_scl -l start=2026-06-01 end=2026-08-31 bbox=2.30,48.60,2.45,48.70

r.in.s1_scl start=2026-06-01 end=2026-08-31 bbox=2.30,48.60,2.45,48.70 \
    relative_orbit=59 polarization=VV output=beauce
```

Download and import for the temporal coherence:

```sh
grass -c XY $HOME/grassdata/s1_beauce -e
grass $HOME/grassdata/s1_beauce/PERMANENT --exec \
    r.in.s1_scl -i start=2026-06-01 end=2026-08-31 \
    bbox=2.30,48.60,2.45,48.70 relative_orbit=59 output=s1
```

Then coregister every date on the first one with *i.sar.coregistration* and
give the results to *i.sar.temporal_coherence*.

## SEE ALSO

*[i.sar.coregistration](i.sar.coregistration.html),
[i.sar.interferometry](i.sar.interferometry.html),
[i.sar.temporal_coherence](i.sar.temporal_coherence.html),
[r.in.s1slc](r.in.s1slc.html),
[r.in.sentinel](r.in.sentinel.html)*

## AUTHORS

Yann Chemin

