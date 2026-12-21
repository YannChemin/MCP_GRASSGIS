<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#weather" class="toc">Weather</a>
  - <a href="#parameters" class="toc">Parameters</a>
  - <a href="#management" class="toc">Management</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#relation-to-the-basgra-fortran" class="toc">Relation to the BASGRA Fortran</a>
  - <a href="#relation-to-graminr-and-t.graminr" class="toc">Relation to GraMinR and t.graminr</a>
  - <a href="#performance" class="toc">Performance</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.basgra* runs BASGRA_N, the BASic GRAssland model with nitrogen cycle and forage quality (Höglind et al., 2020), on every cell of the current computational region, and writes one space-time raster dataset (STRDS) per output variable.

BASGRA simulates a cut, fertilised grass sward on a daily time step:

- growth driven by light interception and a CO2- and temperature-dependent light-use efficiency, with a reserve pool used for regrowth after cuts and in spring;
- vegetative and generative tillers, leaf appearance and elongation, phenology and vernalisation;
- the soil water balance, and the reduction of transpiration and growth by drought;
- **overwintering**: frost hardening and dehardening (LT50), frost kill, snow accumulation and melt, soil freezing and thawing, an iced surface pool, and damage from anaerobic conditions under ice;
- the soil carbon and nitrogen cycle (litter, fast and slow organic matter, mineral nitrogen), plant nitrogen and the nitrogen limitation of growth, nitrogen leaching and N2O/NO emission;
- the cell-wall content and digestibility of leaves and stems, and the crude protein of the shoot.

The simulation runs from **start** to **end** inclusive. Each output variable becomes `<output>_<variable>`, one map per day registered at one-day intervals. Use **-l** to list every variable with its unit; by default a selection is written (`lai`, `dm`, `yield_tot`, `tiltot`, `nmin`, `fngrowth`, `f_protein`, `f_digest_dm`, `lt50`, `sdepth`, `fdepth`), and `variables=all` writes all 108. Outputs report the state at the start of each day, as BASGRA_N does.

### <span id="weather">Weather</span>

Six daily STRDS are needed: **tmin** and **tmax** \[°C\] (or **tavg** for both, which is how BASGRA_N's own Bioforsk weather files are used), **rain** \[mm/day\], **rad_glob** \[MJ/m2/day\], **vp** \[kPa\] and **wind** \[m/s\]. A map must cover every simulated day; **gap_fill** lets a map be carried forward over a few missing days. A weather map that is NULL on a simulated cell is an error: restrict the simulation with **mask**.

The atmospheric CO2 concentration is either a daily STRDS (**co2**) or a constant (**co2_ppm**, default 350 ppm, BASGRA_N's fixed value).

The latitude of each cell is computed from the region, so that the day length is right across a region spanning several degrees; the `lat` of the parameter set is not used.

### <span id="parameters">Parameters</span>

BASGRA_N's 22 calibrated parameter sets are shipped; **-s** lists them and **parameter_set** chooses one. The default, `searheim_timcom`, is the timothy (*Phleum pratense*) set of BASGRA_N's own example run at Særheim, Norway. The other sets cover Norwegian sites (Apelsvoll, Fureneset, Holt, Kvithamar, Særheim, cultivar Grindstad), Finland (Maaninka, Rovaniemi), Sweden (Umeå, Kungsängen, Lanna, Karlslund, Klevarp, Tönnersa) and Canada (Québec, Lacombe, Fredericton).

On top of the set, **parameters** reads a file of `name,value` rows, **parameter_values** sets single values, and **parameter_maps** reads a parameter from a raster so that it varies across the region (soil water contents, for instance). Names are those of BASGRA_N, case-insensitive. Besides its 113 parameters, the initial states that BASGRA_N fixes may be set: `clvdi`, `cstubi`, `drystori`, `fdepthi`, `sdepthi`, `tanaeri`, `wapli`, `wapsi`, `wasi`, `wetstori`, `nrti`, `nshi`, `tilg1i`, `tilg2i`, `tilvi`, `wali`, `o2i`, `csomf0`, `csoms0`, `nlitt0`, `nsomf0`, `nsoms0`. A start in winter, with snow or frozen soil, needs them.

### <span id="management">Management</span>

Cuts come either from **cut_dates**, the same for every cell (a day of year repeats every year, a date applies once), or from **cut_strds**, where a non-zero value cuts that cell on that day (a mowing detection, for instance). Without either the sward is never cut.

Mineral fertilisation is given by **fert_dates** as `date/amount` pairs in kg N/ha; the amounts are multiplied by the parameter `nfertmult`. Atmospheric nitrogen deposition is either a constant (**ndep**) or a calendar (**ndep_dates**), both in kg N/ha/yr; a calendar is interpolated linearly between its points as BASGRA_N does, and must cover the whole simulated period. Two events on the same date are refused.

## <span id="notes">NOTES</span>

### <span id="relation-to-the-basgra-fortran">Relation to the BASGRA Fortran</span>

The model code follows BASGRA_N's Fortran (github.com/MarcelVanOijen/BASGRA_N, 2018). Its test suite compiles that Fortran, in double precision, and compares all 96 outputs both report, day by day: BASGRA_N's Særheim 2000 example run, four years with snow, soil frost and an iced pool, an 8 °C colder climate, the southern hemisphere, the equator, CO2 at 550 ppm and other calibrated sets. They agree to the float32 precision of the output maps. A stored output of BASGRA_N's own single-precision BASGRA.DLL is reproduced to 1e-5.

Where *t.basgra* departs from BASGRA_N:

- **Day length** is that of the current day. BASGRA_N computes it before updating the day of year, so it lags by one day, and its first day uses an uninitialised value.
- **CO2** can vary from day to day (from BASGRAN, D. Cameron, 2022).
- **Initial states** can be set (prepared, but commented out, in BASGRAN).
- **Transpiration at saturation**: with `fwcwet = 1`, as in every shipped set, BASGRA_N divides by zero; the limit (full transpiration below saturation, none at or above it) is used instead.
- **An empty snow pack is cleared**: BASGRA_N reaches the same result through a 0/0 that gfortran happens to resolve that way.
- **A dead sward stays finite**: when a sward dies completely (an extreme winter), BASGRA_N's shoot nitrogen turns NaN and so does every state after it; *t.basgra* keeps a finite, dead sward.
- BASGRAN's ordering, which removes the cut before the day's growth, is not used: it subtracts the harvested shoot nitrogen a day late.

### <span id="relation-to-graminr-and-t.graminr">Relation to GraMinR and t.graminr</span>

The `basgra` model of GraMinR (R) and of *t.graminr* descends from the same Fortran, but carries errors that *t.basgra* does not:

- the day length is zero on every day south of the equator (BASGRA 2014's formula, corrected in BASGRA_N);
- water infiltrating the surface pool is lost (`surfacepool()` does not return it), which only shows with soil frost deeper than 0.2 m;
- a snow depth with no snow left never melts, and goes on insulating the soil: over 1999-2002 at Særheim it lowers the harvested yield from 3174 to 1184 g DM/m2;
- `HardRate` divides by the leaf carbon, NaN once it is zero;
- with remote-sensing evaporation and transpiration given, N2O and NO emission are zero.

### <span id="performance">Performance</span>

Each cell is simulated independently, vectorised over the cells with NumPy, so a run costs about the same per day whatever the number of cells, up to **chunk** cells at a time. The weather is read once into a memory-mapped store. Progress is reported through *g.message* percentages, which MetaMonitor picks up.

## <span id="examples">EXAMPLES</span>

Daily weather STRDS for 2020-2022, two cuts and two dressings a year, 2 kg N/ha/yr deposition, every variable written:

``` sh
g.region raster=elevation res=1000 -p
t.basgra start=2020-01-01 end=2022-12-31 output=bg \
    tmin=era5_tmin tmax=era5_tmax rain=era5_rain rad_glob=era5_rad \
    vp=era5_vp wind=era5_wind \
    cut_dates=160,220 \
    fert_dates=2020-04-25/140,2020-06-10/80,2021-04-25/140,2021-06-10/80,2022-04-25/140,2022-06-10/80 \
    ndep=2 variables=all
t.rast.list bg_yield_tot
```

The same with the Finnish Maaninka calibration, a soil porosity map, and CO2 rising from 410 to 420 ppm (here as a daily STRDS):

``` sh
t.basgra -s
t.basgra start=2020-01-01 end=2022-12-31 output=mk \
    tavg=tmean rain=rain rad_glob=rad vp=vp wind=wind co2=co2_daily \
    parameter_set=maaninka parameter_maps=wcst=soil_porosity \
    cut_dates=170,230 fert_dates=2020-05-10/100,2021-05-10/100,2022-05-10/100
```

## <span id="references">REFERENCES</span>

- Höglind, M., Van Oijen, M., Cameron, D., Persson, T. (2016). *Process-based simulation of growth and overwintering of grassland using the BASGRA model.* Ecological Modelling 335, 1-15. [doi:10.1016/j.ecolmodel.2016.04.024](https://doi.org/10.1016/j.ecolmodel.2016.04.024)
- Höglind, M., Cameron, D., Persson, T., Huang, X., Van Oijen, M. (2020). *BASGRA_N: A model for grassland productivity, quality and greenhouse gas balance.* Ecological Modelling 417, 108925. [doi:10.1016/j.ecolmodel.2019.108925](https://doi.org/10.1016/j.ecolmodel.2019.108925)
- Van Oijen, M., Höglind, M., Hanslin, H.M., Caldwell, N. (2005). *Process-based modeling of timothy regrowth.* Agronomy Journal 97, 1295-1303.
- Thorsen, S.M., Höglind, M. (2010). *Modelling cold hardening and dehardening in timothy. Sensitivity analysis and Bayesian model comparison.* Agricultural and Forest Meteorology 150, 1529-1542.
- Thorsen, S.M., Roer, A.-G., Van Oijen, M. (2010). *Modelling the dynamics of snow cover, soil frost and surface ice in Norwegian grasslands.* Polar Research 29, 110-126.
- Korhonen, P., Palosuo, T., Persson, T., et al. (2018). *Modelling grass yields in northern climates - a comparison of three growth models for timothy.* Field Crops Research 224, 37-47.
- Woodward, S.J.R., Van Oijen, M., Griffiths, W.M., Beukes, P.C., Chapman, D.F. (2020). *Identifying causes of low persistence of perennial ryegrass (Lolium perenne) dairy pasture using the Basic Grassland model (BASGRA).* Grass and Forage Science 75, 45-63.

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [t.create](t.create.html), [t.graminr](t.graminr.html), [t.rast.aggregate](t.rast.aggregate.html), [t.rast.list](t.rast.list.html), [t.rast.univar](t.rast.univar.html), [t.register](t.register.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

BASGRA 2014: Marcel van Oijen, Mats Höglind, David Cameron and Stig Morten Thorsen. BASGRA_N: Marcel van Oijen, Mats Höglind, David Cameron and Tomas Persson.

The parts of *t.basgra* translated from BASGRA_N (nitrogen, soil carbon, forage quality, and BASGRA_N's changes to BASGRA 2014) are under GPL-3.0-or-later, as BASGRA_N is. The BASGRA 2014 processes and the module's own code are under the Unlicense. The installed module as a whole is therefore GPL-3.0-or-later. The `LICENSE` file of the source lists each part.
