<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.crater.freq*** - Crater size-frequency distribution and surface age estimation.  
Reads crater diameters from a CSV file (default) OR from a designated column of a GRASS vector map (typically the output of p.crater), bins them into log-spaced diameter classes, normalises by the mapped area, compares to the Neukum or Hartmann production function, and estimates the surface age in Ga. CSV format: one crater diameter \[km\] per line, lines starting with '#' are skipped. Vector-column values are auto-detected as metres (if max \> 100) or km.

## KEYWORDS

[Planetary](Planetary.html), [Crater Analysis](topic_Crater_Analysis.html), [crater](keywords.html#crater), [chronology](keywords.html#chronology), [size-frequency](keywords.html#size-frequency)

## SYNOPSIS

<div id="name">

**p.crater.freq**  

</div>

**p.crater.freq --help**  

<div id="synopsis">

**p.crater.freq** \[-**trp**\] \[**input**=*string*\] \[**vector**=*name*\] \[**layer**=*string*\] \[**column**=*string*\] **area**=*float* \[**body**=*string*\] \[**output**=*string*\] \[**dmin**=*float*\] \[**dmax**=*float*\] \[**nbins**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Use Hartmann (2005) isochron tables instead of NPF (note: '-h' is reserved for --help)

**-r**  
R-plot mode: output differential R-values R = D^3 \* n / (dD \* area) instead of cumulative N. Normalisation by D^3 makes the production function appear ~flat.

**-p**  
Add Poisson ±1sigma uncertainty column to output CSV (sigma = sqrt(n) / area for cumulative N; propagated for age).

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

**input**=*string*  
CSV file of crater diameters \[km\], one per line. Default input source.

**vector**=*name*  
Name of input vector map

Input crater vector map (alternative to input=). Use together with column=.

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*string*  
Attribute column holding crater diameters (typically Df_pi, D_eq or Dat_pi from p.crater). Required if vector= is given.

**area**=*float* **\[required\]**  
Mapped area \[km^2\]

**body**=*string*  
Target body for production function. Moon: Neukum 1983. Mars: Ivanov 2001. Mercury: Neukum et al. 2001 (scaled Moon). Vesta: Schmedemann et al. 2014 (scaled Moon). Titan: Artemieva & Lunine 2003 (0.5x Moon flux).

Options: *moon, mars, mercury, vesta, titan*

Default: *mars*

**output**=*string*  
Output CSV: diameter bin, N_obs, N_npf

**dmin**=*float*  
Minimum diameter bin \[km\]

Default: *0.1*

**dmax**=*float*  
Maximum diameter bin \[km\]

Default: *100.0*

**nbins**=*integer*  
Number of log-spaced diameter bins (default: 3 per decade)

Default: *18*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#output-csv-columns" class="toc">Output CSV columns</a>
- <a href="#production-functions-and-chronologies" class="toc">PRODUCTION FUNCTIONS AND CHRONOLOGIES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#from-a-csv-catalogue" class="toc">From a CSV catalogue</a>
  - <a href="#from-p.crater-output" class="toc">From p.crater output</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.crater.freq* analyses crater size-frequency distributions (CSFDs) on a planetary surface and estimates a model surface age using the Neukum production function (Moon, Mars, Mercury, Vesta).

Crater diameters can be supplied from EITHER of two sources:

- **`input=file.csv`** (default) - a CSV file with one crater diameter in km per line. Lines starting with `#` are ignored.
- **`vector=mymap` + `column=Df_pi`** - a column in a GRASS vector attribute table. This is the natural follow-on from *p.crater*, which writes the final crater diameter to the `Df_pi` column (in metres). Values larger than 100 are auto-detected as metres and converted to km.

The cumulative size-frequency N(\>=D) is computed in log-spaced diameter bins, then compared to the Neukum production function (NPF) evaluated at the bin centres. The age is estimated from the ratio of observed N(D \>= 1 km) to the NPF value at 1 Ga.

An additional log-log least-squares **power-law fit** `log10(N_cum) = intercept + slope * log10(D)` is computed over the populated bins; the fit parameters and the per-bin RMSE are reported in the run log and as a header in the output CSV.

### <span id="output-csv-columns">Output CSV columns</span>

When `output=` is given, the file contains a header block followed by five whitespace-separated columns:

| Column           | Meaning                                        |
|------------------|------------------------------------------------|
| `D_km`           | Bin centre diameter \[km\]                     |
| `n_in_bin`       | Raw crater count in this bin                   |
| `N_cum_obs`      | Cumulative observed density N(\>=D) \[km^-2\]  |
| `N_npf_age`      | NPF curve at the estimated age, evaluated at D |
| `N_powerlaw_fit` | Least-squares power-law fit value at D         |

The header lines (prefixed by `#`) record the body, area, crater count, estimated age and the fitted power-law slope, intercept and RMSE so the file is self-describing.

## <span id="production-functions-and-chronologies">PRODUCTION FUNCTIONS AND CHRONOLOGIES</span>

| Body    | NPF source                            | Chronology (`-t` flag)                      |
|---------|---------------------------------------|---------------------------------------------|
| Moon    | Neukum 1983 (full polynomial)         | Neukum 1983 chronology function (inversion) |
| Mars    | Ivanov 2001 (full polynomial)         | Hartmann 2005 isochron chi²-fit             |
| Mercury | Neukum et al. 2001 (scaled Moon)      | NPF ratio (warning; no per-body table)      |
| Vesta   | Schmedemann et al. 2014 (scaled Moon) | NPF ratio (warning; no per-body table)      |

**NPF ratio age** (default, no `-t`): age = N1_obs / N1_npf where N1_npf is the per-Ga production at D = 1 km from the polynomial. This is a linear approximation valid for ages \< 3 Ga.

**Moon Neukum 1983 chronology** (`-t`): solves `N(>=1km) = 5.44×10⁻¹⁴ (e^{6.93t} − 1) + 8.38×10⁻⁴ t` for t by bisection. Accounts for the exponential bombardment tail in the Late Heavy Bombardment epoch; more accurate than the NPF ratio for ages \> 3 Ga.

**Mars Hartmann 2005 isochrons** (`-t`): chi-square fit of the observed cumulative CSFD against an 8-age × 16-diameter tabulated isochron grid (Hartmann, *Icarus* 174:294-320, Table 1). Best for multi-epoch martian terrain dating.

Ages \< 0.1 Ga carry large uncertainties regardless of method. `-h` is reserved by GRASS for `--help`.

## <span id="examples">EXAMPLES</span>

### <span id="from-a-csv-catalogue">From a CSV catalogue</span>

Date a volcanic plain on Mars from a CSV of measured diameters:

<div class="code">

    p.crater.freq input=tharsis_craters.csv area=12500 body=mars \
        output=tharsis_csfd.csv

</div>

### <span id="from-p.crater-output">From p.crater output</span>

Use *p.crater* to compute final-diameter estimates on a mapped crater rim vector, then date the surface from the *Df_pi* column:

<div class="code">

    p.crater -b body=moon \
        input=apollo16_rims output=apollo16_scaled \
        impactor_velocity=18000 impactor_density=3000

    p.crater.freq vector=apollo16_scaled column=Df_pi \
        area=2400 body=moon \
        output=apollo16_csfd.csv

</div>

Diameter values are read in metres (auto-detected, then converted to km).

## <span id="references">REFERENCES</span>

- Neukum, G. (1983). *Meteoritenbombardement und Datierung planetarer Oberflaechen.* Habilitation thesis, LMU Munich. (Moon NPF polynomial + chronology function.)
- Neukum, G., Ivanov, B.A., & Hartmann, W.K. (2001). Cratering records in the inner solar system in relation to the lunar reference system. *Space Science Reviews* 96:55-86. [doi:10.1023/A:1011989004263](https://doi.org/10.1023/A:1011989004263) (Mercury NPF scaling.)
- Ivanov, B.A. (2001). Mars/Moon cratering rate ratio estimates. *Space Science Reviews* 96:87-104. [doi:10.1023/A:1011941121102](https://doi.org/10.1023/A:1011941121102) (Mars NPF polynomial.)
- Hartmann, W.K. & Neukum, G. (2001). Cratering chronology and the evolution of Mars. *Space Science Reviews* 96:165-194. [doi:10.1023/A:1011945222010](https://doi.org/10.1023/A:1011945222010)
- Hartmann, W.K. (2005). Martian cratering 8: Isochron refinement and the chronology of Mars. *Icarus* 174:294-320. [doi:10.1016/j.icarus.2004.11.023](https://doi.org/10.1016/j.icarus.2004.11.023) (Mars Hartmann 2005 isochron table.)
- Schmedemann, N. et al. (2014). The cratering record, chronology and surface ages of (4) Vesta in comparison to smaller asteroids and the ages of HED meteorites. *Planetary and Space Science* 103:104-130. [doi:10.1016/j.pss.2014.04.004](https://doi.org/10.1016/j.pss.2014.04.004) (Vesta NPF scaling.)

## <span id="notes">NOTES</span>

Surface-age estimates are only valid for bodies covered by the built-in Neukum production functions (Moon, Mars, Mercury, Vesta). Crater diameters must be supplied in km; CSV comment lines must use `#`. The module does not correct for crater resurfacing or secondary craters — these must be screened from the input population before running.

## <span id="see-also">SEE ALSO</span>

*[p.crater](p.crater.html) - vector crater scaling that produces the diameter columns consumed here, [r.crater](https://grass.osgeo.org/grass-stable/manuals/addons/r.crater.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.crater.freq source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.crater.freq) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.crater.freq))

Latest change: Monday Jun 29 16:44:15 2026 in commit: f417d5583314c8fe1d4e93554fafaff3c257ebb4

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
