# r.series.filter

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.series.filter`
> **Language**: make, python. Entry point: `r.series.filter.py`.
> **Status**: local source; not necessarily published online.

Performs filtering of raster time series X (in time domain).

## Interface (from parser directives / C definitions)

Flags:

- `-c` Try to find optimal parameters for filtering
- `-u` Fit the result curve by upper boundary

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | yes |  | Raster names of equally spaced time series |
| result_prefix | string | yes | no |  | Prefix for raster names of filtered X(t) |
| method | string | no | no | savgol | Used method |
| winsize | integer | no | no | 9 | Length of running window for the filter |
| order | integer | no | no | 2 | Order of the Savitzky-Golay filter |
| opt_points | integer | no | no | 50 | Count of random points used for parameter optimization |
| diff_penalty | double | no | no | 1.0 | Penalty for difference between original and filtered signals |
| deriv_penalty | double | no | no | 1.0 | Penalty for big derivates of the filtered signal |
| iterations | integer | no | no | 1 | Number of iterations |

## Source map

- `r.series.filter.py`: `init_rasters@133`, `open_rasters@144`, `close_rasters@158`, `_filter_up@164`, `_filter@210`, `_non_zero@233`, `_fill_nulls@237`, `fitting_quality@248`, `optimize_params@261`, `_optimize_savgol@311`, `_optimize_median@335`, `filter@354`, `get_val_or_nan@380`, `_get_row_or_nan@390`, `main@400`

## Documentation found in the project

<!-- source: r.series.filter.html -->

## DESCRIPTION

*r.series.filter* is a module to filter raster time series *X* in time domain. It requires *python-scipy* (version 0.14 or later).

*-c*: Find optimal parameters of used filter. The function to optimize depends on difference between original and filtered signals and on derivates of the filtered signal.

*-u*: Filter using upper boundary of the signal values (Useful for vegetation indexes filtering).

*input*: Raster names of equally spaced time series *X*.

*result_prefix*: Prefix for raster names of filterd *X*.

*method*: Filtering method. Implemented filters are Savitzky-Golay filter *savgol* and median filter *median*.

*winsize*: The length of the filter window. *winsize* must be a positive odd integer.

*order*: The order of the polynomial used to fit the samples. The *order* must be less than *winsize* (Savitzky-Golay only).

*iterations*: Number of filtering iterations.

*opt_points*: If *-c* is specifed, then random sample *opt_points* and use them in parameter optimization.

*diff_penalty*: Penalty for difference between original and filtered signals (see Notes).

*deriv_penalty*: Penalty for derivates of filtered signal (see Notes).

## NOTES

*X* must be equally spaced time series. If the series isn't equally spaced, insert NULL raster maps into *X*.

There is a procedure for searching for good filtering parameters: it uses *opt_points* random points and perfoms filtering in that points. The result of the filtering can be tested for quality. The quality function is a trade of two features: accuracy and smoothing. Accuracy can be estimated as the (abs) difference between original and filtered data, quality of smoothing can be estimated as absalute values of the derivates. So there are two parameters *diff_penalty* and *deriv_penalty* that can ajust the trade-of.

So the optimizing procedure performs loop over filtering parameters and calculates the next penalty function:

<div class="code">

    penalty = diff_penalty * sum(abs(Xi-Fi)) + sum(abs(dFi))

</div>

where *Xi* are original signals in the samplig points, *Fi* are filtered signals in the sampling points.

The optimal parameters are used for signal filtering in the whole region.

If *-u* flag is specifed, then filter uses Chen's algorithm (see link bellow). The algorithm is usefull for vegetation indexes filtering. It creates a curve that flows on upper boundary of the signal.

## EXAMPLES

Create test data: *X = sin(t) + E*, where *X* is raster time series, *E* is a error term.

<div class="code">

    for T in $(seq -w 0 10 360)
    do
      name="test_raster"$T
      r.mapcalc -s "$name = sin($T) + rand(-0.3, 0.3)"
    done

</div>

Create smooth raster series using Savitzky-Golay method:

<div class="code">

    maps=$(g.list rast patt="test_*" sep=,)
    r.series.filter input=$maps result_prefix="flt." method=savgol winsize=9 order=2 --o

</div>

Look at the result (plot the curves for a pixel):

<div class="code">

    maps=$(g.list rast patt="test_*" sep=,)
    fmaps=$(g.list rast patt="flt.*" sep=,)

    eval $(g.region -cg)
    i.spectral -g raster=$maps coor=$center_easting,$center_northing out=signal.png
    i.spectral -g raster=$fmaps coor=$center_easting,$center_northing out=flt.png

</div>

<img src="signal.png" data-border="0" alt="Values of the time series in the central point" /> <img src="flt.png" data-border="0" alt="Filtered values of the time series in the central point" />

## REFERENCES

Chen, Jin; Jonsson, Per; Tamura, Masayuki; Gu, Zhihui; Matsushita, Bunkei; Eklundh, Lars. (2004). *A simple method for reconstructing a high-quality NDVI time-series data set based on the Savitzky-Golay filter*. **Remote Sensing of Environment**, 91, 332-344, doi:[10.1016/j.rse.2004.03.014](https://doi.org/10.1016/j.rse.2004.03.014).

## SEE ALSO

*[r.regression.series](r.regression.series.html), [r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html), [r.regression.line](https://grass.osgeo.org/grass-stable/manuals/r.regression.line.html), [g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)*

## AUTHOR

Dmitry Kolesov

<!-- source: r.series.filter.md -->

## DESCRIPTION

*r.series.filter* is a module to filter raster time series *X* in time
domain. It requires *python-scipy* (version 0.14 or later).

*-c*: Find optimal parameters of used filter. The function to optimize
depends on difference between original and filtered signals and on
derivates of the filtered signal.

*-u*: Filter using upper boundary of the signal values (Useful for
vegetation indexes filtering).

*input*: Raster names of equally spaced time series *X*.

*result\_prefix*: Prefix for raster names of filterd *X*.

*method*: Filtering method. Implemented filters are Savitzky-Golay
filter *savgol* and median filter *median*.

*winsize*: The length of the filter window. *winsize* must be a positive
odd integer.

*order*: The order of the polynomial used to fit the samples. The
*order* must be less than *winsize* (Savitzky-Golay only).

*iterations*: Number of filtering iterations.

*opt\_points*: If *-c* is specifed, then random sample *opt\_points* and
use them in parameter optimization.

*diff\_penalty*: Penalty for difference between original and filtered
signals (see Notes).

*deriv\_penalty*: Penalty for derivates of filtered signal (see Notes).

## NOTES

*X* must be equally spaced time series. If the series isn't equally
spaced, insert NULL raster maps into *X*.

There is a procedure for searching for good filtering parameters: it
uses *opt\_points* random points and perfoms filtering in that points.
The result of the filtering can be tested for quality. The quality
function is a trade of two features: accuracy and smoothing. Accuracy
can be estimated as the (abs) difference between original and filtered
data, quality of smoothing can be estimated as absalute values of the
derivates. So there are two parameters *diff\_penalty* and
*deriv\_penalty* that can ajust the trade-of.

So the optimizing procedure performs loop over filtering parameters and
calculates the next penalty function:

```text
penalty = diff_penalty * sum(abs(Xi-Fi)) + sum(abs(dFi))
```

where *Xi* are original signals in the samplig points, *Fi* are filtered
signals in the sampling points.

The optimal parameters are used for signal filtering in the whole
region.

If *-u* flag is specifed, then filter uses Chen's algorithm (see link
bellow). The algorithm is usefull for vegetation indexes filtering. It
creates a curve that flows on upper boundary of the signal.

## EXAMPLES

Create test data: *X = sin(t) + E*, where *X* is raster time series, *E*
is a error term.

```sh
for T in $(seq -w 0 10 360)
do
  name="test_raster"$T
  r.mapcalc -s "$name = sin($T) + rand(-0.3, 0.3)"
done
```

Create smooth raster series using Savitzky-Golay method:

```sh
maps=$(g.list rast patt="test_*" sep=,)
r.series.filter input=$maps result_prefix="flt." method=savgol winsize=9 order=2 --o
```

Look at the result (plot the curves for a pixel):

```sh
maps=$(g.list rast patt="test_*" sep=,)
fmaps=$(g.list rast patt="flt.*" sep=,)

eval $(g.region -cg)
i.spectral -g raster=$maps coor=$center_easting,$center_northing out=signal.png
i.spectral -g raster=$fmaps coor=$center_easting,$center_northing out=flt.png
```

![image-alt](signal.png) ![image-alt](flt.png)

## REFERENCES

Chen, Jin; Jonsson, Per; Tamura, Masayuki; Gu, Zhihui; Matsushita,
Bunkei; Eklundh, Lars. (2004). *A simple method for reconstructing a
high-quality NDVI time-series data set based on the Savitzky-Golay
filter*. **Remote Sensing of Environment**, 91, 332-344,
doi:[10.1016/j.rse.2004.03.014](https://doi.org/10.1016/j.rse.2004.03.014).

## SEE ALSO

*[r.regression.series](r.regression.series.md),
[r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html),
[r.regression.line](https://grass.osgeo.org/grass-stable/manuals/r.regression.line.html),
[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)*

## AUTHOR

Dmitry Kolesov

