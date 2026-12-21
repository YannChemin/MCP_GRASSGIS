# i.hyper.traficability

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.traficability`
> **Language**: make, python. Entry point: `i.hyper.traficability.py`.
> **Status**: local source; not necessarily published online.

Vehicle trafficability and sinkage risk mapping from hyperspectral imagery

## Interface (from parser directives / C definitions)

Flags:

- `-n` Only include bands marked as valid (valid=1)
- `-m` Output individual spectral indicator maps (output_prefix required)
- `-i` Info mode - print spectral coverage and diagnostic capabilities without processing
- `-v` Verbose reporting of spectral indicator computation per band

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map (L2 surface reflectance) |
| vehicle_type | string | no |  |  | Vehicle propulsion type: tracked (continuous belt) or wheeled (required if vehicle_preset not set) |
| weight | double | no |  |  | Total vehicle weight in kg including payload (required if vehicle_preset not set) |
| track_width | double | no |  |  | Width of one track belt in metres (required for vehicle_type=track) |
| track_length | double | no |  |  | Ground contact length of one track belt in metres (required for vehicle_type=track) |
| n_wheels | integer | no |  |  | Number of load-bearing wheels (required for vehicle_type=wheel) |
| tire_diameter | double | no |  |  | Nominal tire outer diameter in metres (required for vehicle_type=wheel) |
| tire_width | double | no |  |  | Nominal tire section width in metres (required for vehicle_type=wheel) |
| inflation_pressure | double | no |  |  | Tire inflation pressure in kPa (optional; used in contact area model for wheeled vehicles) |
| output |  | yes |  |  | Output trafficability risk map (1=safe 2=caution 3=high risk 4=impassable) |
| output_bearing |  | no |  |  | Output estimated soil bearing capacity raster map (kPa) |
| output_clay |  | no |  |  | Output clay content/activity index map (0-1) |
| output_moisture |  | no |  |  | Output soil moisture index map (0-1) |
| output_prefix | string | no |  |  | Prefix for individual spectral indicator output maps (requires -m flag) |
| output_passes |  | no |  |  | Output map of maximum convoy passes before impassable (requires n_vehicles>1) |
| vehicle_preset | string | no |  |  | Named vehicle preset (overrides individual geometry parameters). Generic classes: mbt_tracked, apc_tracked, apc_wheeled, light_wheeled. Specific platforms: see module manual for the full list. |
| weight_mode | string | no |  | full | full: maximum combat weight (ammo, add-on armour, full fuel, crew); half: 50% of the payload above empty weight; empty: hull/dry weight only (no ammo, no troops, minimum fuel). Applies only when vehicle_preset is used. |
| tire_pressure | string | no |  | mid | low: soft/mud terrain — minimum inflation, maximum contact area, best traction; mid: standard cross-country operation; high: road or hard surface — maximum inflation, minimum contact area. Only applies to presets with a Central Tire Inflation System (ctis=True). Attempting to use low or high with a non-CTIS preset raises a fatal error. Ignored when inflation_pressure is explicitly specified. Ignored for tracked vehicles. |
| contact_model | string | no |  | inflation | inflation: A=W*g/p_i, P≈p_i (Freitag/WES standard; recommended for soft ground — contact pressure equals inflation pressure); geometric: fixed 15% deflection δ=0.15*d, load-independent area (Bekker classic, conservative); schmid: load-dependent deflection δ=F_z/K_t (Schmid 1995 / Wong 2010 — requires tire_stiffness or preset K_t value; area and pressure both depend on wheel load). Ignored for tracked vehicles. |
| tire_stiffness | double | no |  |  | Used with contact_model=schmid. Overrides preset tire_stiffness_npm value. Typical range: light 4x4 250000-400000; wheeled 8x8 APC 450000-750000; heavy protected 4x4 450000-600000. If not provided and preset has no K_t estimate, falls back to geometric model. |
| n_vehicles | integer | no |  | 1 | Number of vehicles in convoy/group (1=single; >1 applies pass-count BC degradation) |
| movement_mode | string | no |  | single | Movement mode: single vehicle, column (in-trace), or dispersed (lateral spread) |
| surface_depth |  | no |  |  | Optional raster of soft surface layer depth (m) for two-layer bearing capacity model |
| sublayer_type | string | no |  |  | Sublayer material type when surface_depth is given (sets BC prior for substrate) |
| sublayer_bc | double | no |  |  | Sublayer bearing capacity (kPa); overrides sublayer_type default |
| min_wavelength | double | no |  |  | Minimum wavelength to consider (nm); overrides sensor range |
| max_wavelength | double | no |  |  | Maximum wavelength to consider (nm); overrides sensor range |
| fill_method | string | no |  | none | Fills null pixels (water/vegetation mask) using a chosen method. laplace: harmonic diffusion — solve Laplace PDE over the hole (electrostatics); dct: Gerchberg-Saxton POCS in DCT domain — minimum-frequency fill (holographic optics / compressed sensing); fmm: Fast Marching wavefront propagation from boundary inward (robot path-planning; needs scikit-fmm); ns: Navier-Stokes isophote propagation (computational fluid dynamics; needs opencv-python). fmm and ns fall back to laplace if the dependency is absent. |

## Source map

- `i.hyper.traficability.py`: `get_raster3d_info@738`, `parse_wavelength_from_metadata@746`, `parse_wavelengths_from_3d_comments@769`, `convert_wavelength_to_nm@786`, `_load_hyper_json_bands@799`, `get_all_band_wavelengths@837`, `_load_g3d_lib@948`, `extract_band_slices@983`, `find_band@1029`, `band_map_name@1040`, `assess_coverage@1048`, `print_info@1081`, `make_tmp_name@1140`, `_inpaint_laplace@1148`, `_inpaint_dct@1183`, `_inpaint_fmm@1218`, `_inpaint_ns@1268`, `fill_masked_pixels@1300`, `remove_tmp_maps@1408`, `compute_vehicle_pressure@1420`, `compute_band_depth@1536`, `compute_ratio@1556`, `compute_ndx@1570`, `compute_constant@1585`, `compute_all_indicators@1597`, `build_bearing_capacity_map@1832`, `apply_pass_count_degradation@1894`, `apply_two_layer_model@1929`, `build_passes_map@1983`, `build_risk_map@2007`, `set_risk_colors@2040`, `set_bearing_colors@2052`, `set_index_colors@2066`, `set_risk_categories@2076`, `set_map_metadata@2082`, `output_indicator_maps@2096`, `main@2137`

## Documentation found in the project

<!-- source: i.hyper.traficability.html -->

## MODULE OVERVIEW

<img src="doc/module_diagram.png" style="max-width:100%; border:1px solid #ccc; padding:4px;" alt="i.hyper.traficability — inputs, pipeline, and outputs" />

Dashed boxes and arrows indicate optional paths activated by *surface_depth*, *n_vehicles \> 1*, *fill_method*, or the *-m* flag. Solid paths are always executed.

## DESCRIPTION

*i.hyper.traficability* assesses the risk of a vehicle sinking into soft ground by combining (a) the vehicle's computed ground contact pressure with (b) a pixel-wise soil bearing capacity estimated from hyperspectral imagery.

The module takes a hyperspectral 3D raster (L2 surface reflectance, typically produced by [i.hyper.import](i.hyper.import.html)) and vehicle parameters as input. It produces a 4-class trafficability risk map together with optional continuous bearing-capacity, clay-content, moisture-index, and maximum-convoy-passes maps.

51 named vehicle presets span all major nations and categories (MBT, IFV, tracked APC, wheeled 8×8 APC, wheeled light 4×4). Three load states (*weight_mode*), three CTIS inflation levels (*tire_pressure*), and three tire contact-area models (*contact_model*) allow the full pressure spectrum of any platform to be mapped. Convoy effects (pass-count bearing capacity degradation), layered soil (soft overburden over a stiffer substrate), and inpainting of vegetation/water masked pixels are all supported.

*i.hyper.traficability* is part of the **i.hyper** module family for hyperspectral data analysis in GRASS GIS.

## VEHICLE MODEL

### Vehicle presets and load states

The *vehicle_preset* option selects a named platform (51 presets covering all major categories and nations). Three further options refine the computed ground pressure:

#### weight_mode — load state

| weight_mode      | Weight used                                                        | Intended use                                         |
|------------------|--------------------------------------------------------------------|------------------------------------------------------|
| `full` (default) | Maximum combat weight: full ammo, add-on armour, full fuel, crew   | Worst-case planning; forward assault                 |
| `half`           | Midpoint between empty and full weight (50% of payload above hull) | Typical operational resupply margin; convoy movement |
| `empty`          | Dry/hull weight: no ammo, no troops, minimum fuel                  | Ferry or recovery planning; best-case trafficability |

For tracked vehicles P ∝ W (linear), so the three modes span a pressure range of roughly ±5–10%. For wheeled vehicles using *contact_model* = `schmid`, P ∝ √W, producing a narrower but still meaningful range.

#### tire_pressure — CTIS inflation state (wheeled CTIS presets only)

A Central Tire Inflation System (CTIS) allows the crew to adjust tire inflation pressure while moving, optimising the contact area for the current terrain. 14 wheeled presets are CTIS-equipped; the remaining 8 have fixed inflation.

| tire_pressure   | Inflation level                 | Effect                                                                     | Terrain                        |
|-----------------|---------------------------------|----------------------------------------------------------------------------|--------------------------------|
| `low`           | Minimum inflation pressure      | Largest contact area; lowest ground pressure; maximum traction             | Soft mud, sand, boggy ground   |
| `mid` (default) | Standard cross-country pressure | Balanced contact area and rolling resistance                               | Mixed / off-road cross-country |
| `high`          | Maximum inflation pressure      | Smallest contact area; highest ground pressure; minimum rolling resistance | Paved road / hard surface      |

**Capability guard:** using `tire_pressure=low` or `high` with a non-CTIS preset raises a fatal error. Use `tire_pressure=mid` (default) or supply an explicit *inflation_pressure* value for non-CTIS vehicles. An explicit *inflation_pressure* option always overrides *tire_pressure*.

**CTIS-equipped presets:** `stryker`, `boxer`, `vbci`, `piranha5`, `patria_amv`, `btr82a`, `btr90`, `zbl09`, `jltv`, `matv`, `dingo2`, `eagle5`, `pvp`, `foxhound`.

**Fixed-inflation presets (no CTIS):** `hmmwv`, `vbl`, `jackal2`, `tigr`, `rg31_nyala`, `casspir`, `apc_wheeled` (generic), `light_wheeled` (generic).

Individual geometry options (*track_width*, *weight*, etc.) override preset values when provided alongside a preset.

#### Generic class presets (backward-compatible)

| Preset          | Type      | Full (kg) | Empty (kg) | Contact geometry                         | P_full (kPa) | Representative platforms                |
|-----------------|-----------|-----------|------------|------------------------------------------|--------------|-----------------------------------------|
| `mbt_tracked`   | track     | 62,000    | 57,000     | 2 × 0.635 m × 4.8 m                      | ~100         | Leclerc, M1A2 Abrams, Leopard 2A6       |
| `apc_tracked`   | track     | 15,000    | 12,000     | 2 × 0.45 m × 2.8 m                       | ~58          | AMX-10P, M113, BMP-2, CV90              |
| `apc_wheeled`   | wheel 8×8 | 22,000    | 17,000     | 8 tires, 1.05 m × 0.395 m, 380 kPa infl. | ~380         | VBCI, Stryker M1126, Boxer, Piranha V   |
| `light_wheeled` | wheel 4×4 | 7,500     | 5,500      | 4 tires, 0.90 m × 0.335 m, 290 kPa infl. | ~290         | Panhard VBL, JLTV, RG-31 Nyala, Dingo 2 |

#### Specific platform presets — Main Battle Tanks

| Preset key    | Platform         | Nation | Full (kg) | Empty (kg) | Track b × L (m) | P_full (kPa) |
|---------------|------------------|--------|-----------|------------|-----------------|--------------|
| `m1a1_abrams` | M1A1 Abrams      | US     | 57,154    | 54,000     | 0.635 × 4.58    | 96           |
| `m1a2_sep`    | M1A2 SEPv3       | US     | 66,000    | 60,000     | 0.635 × 4.58    | 111          |
| `leopard2a6`  | Leopard 2A6      | DE     | 62,500    | 59,000     | 0.635 × 4.56    | 106          |
| `leopard2a7`  | Leopard 2A7+     | DE     | 68,000    | 59,000     | 0.635 × 4.56    | 115 ⚠        |
| `leclerc`     | Leclerc          | FR     | 56,700    | 54,000     | 0.635 × 4.80    | 91           |
| `challenger2` | Challenger 2     | GB     | 62,500    | 59,000     | 0.610 × 4.50    | 112          |
| `challenger3` | Challenger 3     | GB     | 66,000    | 59,000     | 0.610 × 4.50    | 118 ⚠        |
| `t72b3`       | T-72B3           | RU     | 46,000    | 41,500     | 0.580 × 4.37    | 89           |
| `t80bvm`      | T-80BVM          | RU     | 46,000    | 42,000     | 0.580 × 4.37    | 89           |
| `t90m`        | T-90M Proryv     | RU     | 48,000    | 43,000     | 0.580 × 4.37    | 93           |
| `type99a`     | Type 99A         | CN     | 58,000    | 53,000     | 0.635 × 4.44    | 101 ⚠        |
| `type96b`     | Type 96B         | CN     | 42,000    | 38,000     | 0.580 × 4.20    | 85 ⚠         |
| `merkava4`    | Merkava Mk4      | IL     | 65,000    | 60,000     | 0.650 × 4.80    | 102          |
| `k2_panther`  | K2 Black Panther | KR     | 55,000    | 51,000     | 0.635 × 4.40    | 97           |
| `type10`      | Type 10          | JP     | 48,000    | 44,000     | 0.550 × 3.70    | 116          |
| `type90`      | Type 90          | JP     | 50,200    | 46,000     | 0.600 × 4.00    | 103          |

#### Specific platform presets — IFV / APC tracked

| Preset key     | Platform           | Nation | Full (kg) | Empty (kg) | Track b × L (m) | P_full (kPa) |
|----------------|--------------------|--------|-----------|------------|-----------------|--------------|
| `m2a3_bradley` | M2A3 Bradley       | US     | 32,000    | 27,500     | 0.533 × 3.70    | 80           |
| `m113a3`       | M113A3             | US     | 11,200    | 8,600      | 0.381 × 2.70    | 53           |
| `puma_base`    | Puma IFV (Level A) | DE     | 31,500    | 29,000     | 0.490 × 3.70    | 85           |
| `puma_full`    | Puma IFV (Level E) | DE     | 43,000    | 29,000     | 0.490 × 3.70    | 116          |
| `marder1a5`    | Marder 1A5         | DE     | 28,200    | 25,000     | 0.450 × 3.40    | 90           |
| `amx10p`       | AMX-10P            | FR     | 14,200    | 11,800     | 0.400 × 3.00    | 58           |
| `bmp3`         | BMP-3              | RU     | 22,700    | 18,700     | 0.380 × 3.50    | 84           |
| `zbd04a`       | ZBD-04A            | CN     | 26,500    | 22,000     | 0.450 × 3.50    | 83 ⚠         |
| `cv9035`       | CV9035             | SE     | 35,000    | 30,000     | 0.500 × 3.70    | 93           |
| `namer`        | Namer              | IL     | 60,000    | 56,000     | 0.640 × 4.60    | 100          |
| `as21`         | AS21 Redback       | KR     | 42,000    | 35,000     | 0.560 × 4.00    | 92 ⚠         |

#### Specific platform presets — Wheeled APC / IFV 8×8

All 8×8 presets are CTIS-equipped. Inflation columns: low = mud/soft, mid = cross-country (default), high = road. K<sub>t</sub> values are estimated (³) and used with *contact_model* = `schmid`.

| Preset key   | Platform      | Nation | Full (kg) | Empty (kg) | Tires (n × d × b m) | p<sub>low</sub> (kPa) | p<sub>mid</sub> (kPa) | p<sub>high</sub> (kPa) | K<sub>t</sub>³ (kN/m) |
|--------------|---------------|--------|-----------|------------|---------------------|-----------------------|-----------------------|------------------------|-----------------------|
| `stryker`    | Stryker M1126 | US     | 19,100    | 15,100     | 8 × 1.07 × 0.395    | 150                   | 280                   | 420                    | 500                   |
| `boxer`      | Boxer IFV     | DE     | 36,000    | 28,000     | 8 × 1.09 × 0.378    | 150                   | 350                   | 450                    | 700                   |
| `vbci`       | VBCI          | FR     | 25,000    | 19,000     | 8 × 1.04 × 0.335    | 130                   | 280                   | 400                    | 550                   |
| `piranha5`   | Piranha V     | CH     | 30,000    | 23,000     | 8 × 1.07 × 0.395    | 150                   | 320                   | 420                    | 600                   |
| `patria_amv` | Patria AMV    | FI     | 26,000    | 18,000     | 8 × 1.09 × 0.378    | 120                   | 300                   | 420                    | 560                   |
| `btr82a`     | BTR-82A       | RU     | 14,500    | 11,500     | 8 × 0.97 × 0.330    | 80                    | 200                   | 310                    | 400                   |
| `btr90`      | BTR-90        | RU     | 20,000    | 16,000     | 8 × 1.00 × 0.355    | 100                   | 240                   | 360                    | 480 ⚠                 |
| `zbl09`      | ZBL-09        | CN     | 21,000    | 16,000     | 8 × 1.00 × 0.355    | 100                   | 250                   | 360                    | 490 ⚠                 |

#### Specific platform presets — Light wheeled 4×4

CTIS = Central Tire Inflation System fitted as standard. For CTIS=Yes, three inflation levels are available via *tire_pressure*. For CTIS=No, a single fixed inflation pressure is used (*tire_pressure=mid* only; `low` or `high` will raise a fatal error). K<sub>t</sub> values are estimated (³).

| Preset key   | Platform        | Nation | Full (kg) | Empty (kg) | Tires (n × d × b m) | CTIS | p<sub>low</sub> (kPa) | p<sub>mid</sub> (kPa) | p<sub>high</sub> (kPa) | K<sub>t</sub>³ (kN/m) |
|--------------|-----------------|--------|-----------|------------|---------------------|------|-----------------------|-----------------------|------------------------|-----------------------|
| `jltv`       | JLTV (Oshkosh)  | US     | 6,350     | 4,200      | 4 × 0.86 × 0.285    | Yes  | 80                    | 170                   | 240                    | 350                   |
| `hmmwv`      | HMMWV           | US     | 4,670     | 3,200      | 4 × 0.94 × 0.318    | No   | — fixed 220 —         |                       |                        | 300                   |
| `matv`       | M-ATV           | US     | 14,700    | 11,000     | 4 × 1.168 × 0.381   | Yes  | 80                    | 200                   | 350                    | 550                   |
| `dingo2`     | Dingo 2         | DE     | 12,600    | 9,800      | 4 × 1.07 × 0.365    | Yes  | 100                   | 200                   | 280                    | 520                   |
| `eagle5`     | Eagle V         | CH     | 13,000    | 10,000     | 4 × 1.07 × 0.365    | Yes  | 100                   | 200                   | 280                    | 530                   |
| `vbl`        | Panhard VBL     | FR     | 3,500     | 2,800      | 4 × 0.75 × 0.280    | No   | — fixed 220 —         |                       |                        | 220                   |
| `pvp`        | PVP Arquus      | FR     | 6,700     | 5,200      | 4 × 0.78 × 0.285    | Yes  | 80                    | 180                   | 240                    | 340                   |
| `jackal2`    | Jackal 2        | GB     | 7,000     | 5,500      | 4 × 0.78 × 0.318    | No   | — fixed 250 —         |                       |                        | 360                   |
| `foxhound`   | Foxhound (LPPV) | GB     | 7,500     | 5,800      | 4 × 0.82 × 0.315    | Yes  | 100                   | 200                   | 280                    | 390                   |
| `tigr`       | GAZ Tigr        | RU     | 5,500     | 4,200      | 4 × 0.74 × 0.235    | No   | — fixed 220 —         |                       |                        | 280                   |
| `rg31_nyala` | RG-31 Nyala     | ZA     | 9,000     | 6,500      | 4 × 1.07 × 0.395    | No   | — fixed 350 —         |                       |                        | 440                   |
| `casspir`    | Casspir Mk6     | ZA     | 12,580    | 9,200      | 4 × 1.07 × 0.395    | No   | — fixed 280 —         |                       |                        | 520                   |

⚠ = estimated from class analogue or hull-photo geometry; treat as ±5–10%. Sources: Jane's IHS (public summaries), GlobalSecurity.org, manufacturer datasheets, BTVT.info (Russian vehicles).

**Note:** wheeled vehicles have 3–5× higher contact pressure than a tracked APC of similar weight, making them significantly more vulnerable on soft clay soils despite their lower mass.

### Ground pressure computation — tracked vehicle

    A_contact = 2 × track_length × track_width   [m²]
    P = W × g / A_contact                         [Pa → kPa]

where L is the ground-contact length per track (m), b the track width (m), W the vehicle weight (kg), and g = 9.81 m/s².

### Ground pressure computation — wheeled vehicles (contact_model)

Three models are available, selected by *contact_model*:

| contact_model         | Formula                                                                 | Reference                     | Use case                                                               |
|-----------------------|-------------------------------------------------------------------------|-------------------------------|------------------------------------------------------------------------|
| `inflation` (default) | A = W×g / p<sub>i</sub> ; P ≈ p<sub>i</sub>                             | Freitag 1965; WES standard    | Soft deformable ground; P equals inflation pressure regardless of load |
| `geometric`           | δ = 0.15×d ; A<sub>wheel</sub> = (π/4)×b×sqrt(d×δ)                      | Bekker 1960                   | Load-independent area; conservative; no inflation data needed          |
| `schmid`              | δ = F<sub>z</sub>/K<sub>t</sub> ; A<sub>wheel</sub> = (π/4)×b×sqrt(d×δ) | Schmid 1995; Li 2013 eq. 2.41 | Load-dependent deflection and pressure; requires K<sub>t</sub>         |

#### Inflation model

    A_total  = W × g / p_i   [m²]
    P_ground = p_i             [kPa]

Deformable ground: the tire flattens until internal pressure and contact pressure equilibrate (Bekker 1960, Schuring 1968). Recommended for wheeled vehicles on soft soils and for CTIS-equipped presets.

#### Geometric model (Bekker 1960)

    A_wheel = (π/4) × tire_width × sqrt(tire_diameter × 0.15 × tire_diameter)
    A_total = n_wheels × A_wheel
    P = W × g / A_total

#### Schmid load-dependent model (Schmid 1995 / Li 2013)

    F_z     = W × g / n_wheels               [N per wheel]
    δ       = F_z / K_t                        [m deflection]
    A_wheel = (π/4) × tire_width × sqrt(tire_diameter × δ)
    A_total = n_wheels × A_wheel
    P       = W × g / A_total

K<sub>t</sub> is the tire vertical stiffness in N/m, supplied via *tire_stiffness* or the preset's *tire_stiffness_npm* field (estimated values; marked ³ in preset tables). Contact area and pressure both depend on load, making this model responsive to *weight_mode*. Typical military tire K<sub>t</sub> values:

| Vehicle class                           | K<sub>t</sub> range (N/m) |
|-----------------------------------------|---------------------------|
| Light 4×4 (\<5 t, VBL/Tigr size)        | 200,000–300,000           |
| Light CTIS 4×4 (HMMWV/JLTV size)        | 300,000–450,000           |
| Heavy protected 4×4 MRAP (M-ATV/Dingo2) | 450,000–600,000           |
| Wheeled 8×8 APC (Stryker/BTR class)     | 400,000–600,000           |
| Heavy 8×8 IFV (Boxer/Piranha class)     | 600,000–800,000           |

## SPECTRAL SOIL INDICATORS

All indicators are computed per-pixel from the hyperspectral reflectance cube using band depths or ratios at diagnostic wavelengths:

| Indicator         | Wavelengths (nm)   | Physical meaning                                                      |
|-------------------|--------------------|-----------------------------------------------------------------------|
| free_water_970    | 920 / 970 / 1020   | Liquid water in soil pores (O-H combination; Hunt 1977)               |
| clay_water_1450   | 1380 / 1450 / 1520 | Clay-adsorbed and interlayer water (1st O-H overtone; Ben-Dor 1995)   |
| liquid_water_1900 | 1800 / 1900 / 2000 | Bulk liquid water (H-O-H combination; Hunt 1977)                      |
| moisture_total    | composite          | Weighted moisture index (0–1): 0.35×970nm + 0.25×1450nm + 0.40×1900nm |
| aloh_2200         | 2100 / 2200 / 2280 | Al-OH band depth → kaolinite, illite, muscovite content               |
| aloh_position     | 2165 / 2220        | Ratio \>1 = kaolinite; \<1 = illite/smectite (expansive)              |
| smectite_2210     | 2185 / 2210 / 2240 | Smectite/montmorillonite absorption (broad single feature)            |
| mgoh_2320         | 2250 / 2320 / 2400 | Mg-OH band depth → smectite (expansive), chlorite                     |
| clay_total        | composite          | Clay content proxy (0–1): min(1, 4×aloh_2200 + 2×mgoh_2320)           |
| clay_activity     | composite          | Expansive-clay fraction (0–1): smectite + Mg-OH + illite signal       |
| ndvi              | 678 / 800          | Vegetation mask: NDVI \> 0.40 → class 0 (masked)                      |
| ndwi              | 560 / 860          | Surface water (McFeeters 1996): \>0.05 → BC = 3 kPa; \>0.20 → class 0 |

## BEARING CAPACITY MODEL

### Single-vehicle spectral model

The model estimates soil bearing capacity from spectral proxies using a Bekker-Wong inspired formulation calibrated to field ranges (Saarilahti 2002; Wong 2010).

#### Dry bearing capacity (C<sub>p</sub> = clay fraction, A<sub>s</sub> = expansive clay fraction)

    BC_dry = 300 − 200 × C_p − 30 × C_p × A_s   [kPa]

End members: rock/sand = 300 kPa; pure kaolinite = 100 kPa; pure smectite = 70 kPa.

#### Moisture reduction (M = moisture index 0–1)

    factor_kaolinite = (1 − M)^1.5    (low sensitivity; RI ≈ 1.3)
    factor_smectite  = (1 − M)^3.0    (high sensitivity; RI ≈ 1.7)
    factor = A_s × factor_smectite + (1 − A_s) × factor_kaolinite
    BC = max(3.0, BC_dry × factor)

The Remolding Index (RI) exponents are derived from WES empirical data (Freitag 1966; Nuttall 1976). Smectite clays (high plasticity index) lose strength much faster with increasing moisture than kaolinite clays.

#### Surface water override

NDWI \> 0.05 → BC = 3 kPa (standing water / saturated surface)

### Two-layer model (optional surface_depth input)

When a *surface_depth* raster is provided, a Meyerhof-Hanna (1978) punch-through correction is applied to account for soft overburden over a stiffer (or softer) substrate.

#### Critical depth

    H_crit = 0.5 × sqrt(contact_area_m2)

For the canonical presets:

| Preset        | Contact area (m²) | H_crit (m) |
|---------------|-------------------|------------|
| mbt_tracked   | 6.10              | 1.24       |
| apc_tracked   | 2.52              | 0.79       |
| apc_wheeled   | 0.57              | 0.38       |
| light_wheeled | 0.26              | 0.25       |

Wheeled vehicles have small contact areas and therefore very shallow critical depths. Even a 25 cm dry surface crust over saturated plastic clay provides no substrate benefit for a light 4×4 vehicle.

#### Composite bearing capacity

    If H < H_crit:
      BC_composite = BC_surface + (BC_sublayer − BC_surface) × (1 − H/H_crit)²
    If H ≥ H_crit:
      BC_composite = BC_surface   (substrate unreachable)

When *sublayer_bc* \< BC_surface (e.g. desiccated crust over saturated clay beneath), BC_composite is correctly *reduced* below the spectral surface estimate.

#### Sublayer type priors (kPa)

| sublayer_type | BC_sublayer (kPa) | Example                                            |
|---------------|-------------------|----------------------------------------------------|
| rock          | 2000              | Granite, basalt, limestone                         |
| gravel        | 800               | Dense gravel, cobble                               |
| hard          | 400               | Dense sand, laterite, stiff gravel                 |
| moderate      | 200               | Medium-dense sand, moderately stiff clay (default) |
| fine          | 80                | Loose sand, soft silt                              |
| clay          | 30                | Soft to medium plastic clay                        |

Sources: Terzaghi (1943) Table 4-1; US Army FM 3-34.170 Table B-3 (USCS soil classes).

### Convoy pass-count degradation (optional n_vehicles \> 1)

When *n_vehicles* \> 1 and *movement_mode* =  `column`, a per-pixel bearing capacity reduction is applied following WES empirical pass-count data (Turnage & Freitag 1979; Nuttall 1976):

    k_remold = 0.05 + 0.10 × clay_activity   [per-pixel, spectral]
    f_pass   = max(0.20, 1 − k_remold × ln(N_eff))
    BC_column = BC_spectral × f_pass          (clamped to BC ≥ 3 kPa)

where N_eff = n_vehicles for column mode (all vehicles follow the same rut).

*k_remold* ranges from 0.05 (kaolinite, low plasticity) to 0.15 (smectite, high plasticity). For a company column (14 vehicles) on smectite-dominated soil, BC may drop to ~55% of its undisturbed value. For a battalion column (60 vehicles), BC may drop to ~30–40%.

In `dispersed` or `single` mode, no degradation is applied (N_eff = 1, no track overlap).

### Reference bearing capacity values

| Soil condition             | Approx. BC (kPa) |
|----------------------------|------------------|
| Rock / dry gravel-sand     | \> 200           |
| Dry loam / kaolinite clay  | 80 – 200         |
| Moist kaolinite clay       | 40 – 80          |
| Wet clay / illite-smectite | 15 – 40          |
| Saturated smectite mud     | 5 – 15           |
| Standing water / peat      | \< 5             |

## RISK CLASSIFICATION

| Class | Label      | Condition (P = vehicle pressure, BC = effective bearing capacity)                                                                                                                                                            |
|-------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0     | Masked     | NDVI \> 0.40 (vegetation) or NDWI \> 0.20 (open water) — or outside the sensor swath (no data). When *fill_method* is active, inside-swath class-0 pixels are replaced by interpolated values (see MASKED PIXEL INPAINTING). |
| 1     | Low risk   | P/BC \< 0.30 — large safety margin, multiple passes possible                                                                                                                                                                 |
| 2     | Caution    | 0.30 ≤ P/BC \< 0.70 — approaching bearing limit                                                                                                                                                                              |
| 3     | High risk  | 0.70 ≤ P/BC \< 1.00 — sinkage probable; avoid or use engineering support                                                                                                                                                     |
| 4     | Impassable | P/BC ≥ 1.00 — bearing capacity exceeded; vehicle will sink                                                                                                                                                                   |

## MASKED PIXEL INPAINTING (fill_method)

By default the risk map stores category 0 for all pixels where the soil surface is obscured by vegetation (NDVI \> 0.40) or open water (NDWI \> 0.20). The *fill_method* option replaces **inside-swath** class-0 pixels with values interpolated from the surrounding valid soil pixels. Pixels outside the sensor swath (no hyperspectral data) are never modified.

The swath boundary is inferred from the bearing capacity map: null BC cells mark the outside-swath footprint. Outside-swath pixels are temporarily set to the mean of valid soil values during inpainting so they act as neutral Dirichlet boundary conditions and do not pull the solution toward zero at the image edge.

Four algorithms are available:

| fill_method | Algorithm                                                                                                                                                           | Physical analogy                        | Dependencies                                    |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|-------------------------------------------------|
| `laplace`   | Harmonic diffusion — solve Laplace PDE (∇²u = 0) as a sparse linear system over the masked region (Dirichlet BCs at valid pixels)                                   | Electrostatics / heat equilibration     | scipy (standard)                                |
| `dct`       | Gerchberg-Saxton POCS in the DCT domain: iterate DCT → truncate weak spectral components → IDCT → restore known pixels (200 iterations, top 60% of DCT energy kept) | Holographic optics / compressed sensing | scipy (standard)                                |
| `fmm`       | Fast Marching Method: wavefront propagation inward from the mask boundary, filling each pixel with a distance-weighted average of boundary values                   | Robot path-planning / geodesic distance | scikit-fmm (falls back to laplace if absent)    |
| `ns`        | Navier-Stokes isophote propagation: diffuses image gradient (isophotes) into the hole, preserving edge structure                                                    | Computational fluid dynamics            | opencv-python (falls back to laplace if absent) |

**Which method to choose:**

- `laplace`: fastest, smooth, appropriate when vegetation patches are small relative to surrounding soil variability. No extra dependencies.
- `dct`: good for large homogeneous regions; may over-smooth fine spatial structure. No extra dependencies.
- `fmm`: follows the spatial gradient direction of boundary pixels inward; preserves linear features (roads, ridges) better than laplace near patch edges.
- `ns`: highest structural fidelity for large irregular patches; slowest; best for scenes with strong spatial gradients beneath the vegetation canopy.

**What is NOT inpainted:**

- Bearing capacity (*output_bearing*): outside-swath null cells remain null; no inpainting is applied.
- Maximum passes (*output_passes*): value 0 is ambiguous (impassable soil vs. no-data), so no inpainting is applied.
- Clay and moisture index maps: these have no categorical vegetation mask; no inpainting is applied.

## OUTPUTS

| Option             | Content                                                                                                                  | Units / range      |
|--------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------|
| output             | Trafficability risk class (required). With fill_method, inside-swath class-0 pixels are replaced by interpolated values. | integer 0–4        |
| output_bearing     | Effective soil bearing capacity                                                                                          | kPa, float, 3–300+ |
| output_clay        | Clay content index                                                                                                       | float 0–1          |
| output_moisture    | Soil moisture index                                                                                                      | float 0–1          |
| output_passes      | Max convoy passes before impassable (0 = already impassable, 200 = stable). Requires output_bearing to also be set.      | integer 0–200      |
| output_prefix + -m | All 12 spectral indicator maps                                                                                           | float              |

## NOTES

The bearing capacity model is a first-order spectral approximation calibrated to match published field ranges (Saarilahti 2002; Wong 2010; WES data after Nuttall 1976). It does not replace in-situ geotechnical investigation. Key assumptions and limitations:

- Hyperspectral SWIR analysis probes only the top ~0.1–1 mm of the soil column. Buried wet layers below dry crusts are not detected by the spectral model (Stenberg et al. 2010; Richter et al. 2009).
- Clay-type discrimination (kaolinite vs. smectite) requires SWIR bands covering 2100–2400 nm with adequate SNR.
- Moisture detection requires NIR (970 nm) and/or SWIR (1450, 1900 nm) bands.
- Vegetation-covered areas (NDVI \> 0.40) are assigned class 0. With *fill_method* the inpainted values assume the soil immediately around the vegetation patch continues beneath it — this is geologically plausible but geotechnically unverified.
- For tracked vehicles the model assumes flat, uniform ground-track contact. Actual sinkage on deformable ground depends on Bekker's pressure-sinkage exponent n and moduli k<sub>c</sub>, k<sub>φ</sub>, which require in-situ measurement (Bekker 1960).
- The pass-count degradation model uses a logarithmic approximation of the WES empirical data (Turnage & Freitag 1979). It is calibrated for clay soils; sandy soils degrade more slowly. A minimum residual BC of 20 % is enforced.
- The two-layer model uses the Meyerhof-Hanna (1978) punch-through formula. For H ≫ H_crit, the substrate provides no benefit and BC equals the surface spectral estimate (conservative default when no *surface_depth* input is given).
- Global surface depth data from SoilGrids250m (Hengl et al. 2017) parameter `BDTICM` (depth to bedrock, cm) can be used as a 250 m resolution *surface_depth* input after resampling.

Spectral resolution requirements:

- Full analysis (clay + moisture): VNIR + SWIR 400–2500 nm (e.g. AVIRIS, HyMap, PRISMA, Planet Tanager)
- Clay-only (no moisture): SWIR 2100–2400 nm
- Moisture-only (no clay): NIR/SWIR 900–2000 nm

## EXAMPLES

### 1. Quick start with vehicle preset

``` sh
# Tracked main battle tank — one command, preset fills all geometry
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=mbt_risk \
  output_bearing=mbt_bc

# All four canonical vehicle classes
for PRESET in mbt_tracked apc_tracked apc_wheeled light_wheeled; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=${PRESET} \
    output=risk_${PRESET} \
    output_bearing=bc_${PRESET}
done
```

### 2. Custom tracked vehicle (M113 APC)

``` sh
i.hyper.traficability \
  input=ref \
  vehicle_type=track \
  weight=11000 \
  track_width=0.381 \
  track_length=2.40 \
  output=m113_risk \
  output_bearing=m113_bc \
  output_clay=m113_clay \
  output_moisture=m113_moisture
```

### 3. Wheeled vehicle with inflation pressure (Stryker 8×8)

``` sh
i.hyper.traficability \
  input=ref \
  vehicle_type=wheel \
  weight=16470 \
  n_wheels=8 \
  tire_diameter=1.02 \
  tire_width=0.395 \
  inflation_pressure=380 \
  output=stryker_risk \
  output_bearing=stryker_bc \
  -v
```

### 4. Convoy effect — company column of 14 tracked APCs

``` sh
# Single APC (reference)
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  n_vehicles=1 \
  output=apc_risk_single \
  output_bearing=apc_bc_single

# 14-vehicle company column (same track rut — WES pass-count degradation applied)
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  n_vehicles=14 \
  movement_mode=column \
  output=apc_risk_column14 \
  output_bearing=apc_bc_column14 \
  output_passes=apc_passes_column14
```

The output *apc_bc_column14* will show reduced bearing capacity (20–45% reduction on smectite soils). The *apc_passes_column14* map gives the maximum number of convoy passes each pixel can sustain before becoming impassable for this vehicle.

### 5. Dispersed formation (no track overlap)

``` sh
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  n_vehicles=30 \
  movement_mode=dispersed \
  output=apc_risk_dispersed
# BC equals single-vehicle case — no degradation applied
```

### 6. Two-layer bearing capacity (shallow soil over rock)

``` sh
# Create a constant 0.5 m surface depth raster
r.mapcalc expression="surface_depth_m = 0.5" --overwrite

# APC on thin alluvial crust over laterite/hard substrate
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  surface_depth=surface_depth_m \
  sublayer_type=hard \
  output=apc_risk_2layer \
  output_bearing=apc_bc_2layer
```

Using SoilGrids depth-to-bedrock as surface_depth input (after download and resampling from 250 m to the current region resolution):

``` sh
# Resample SoilGrids BDTICM (in cm) to current region, convert to metres
r.resamp.interp input=soilgrids_bdticm_cm output=bdticm_30m method=bilinear
r.mapcalc expression="surface_depth_m = bdticm_30m / 100.0" --overwrite

i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  surface_depth=surface_depth_m \
  sublayer_type=moderate \
  output=mbt_risk_soilgrids \
  output_bearing=mbt_bc_soilgrids
```

### 7. Two-layer with explicit sublayer bearing capacity

``` sh
# Soft clay surface (0.8 m) over dense gravel (600 kPa) — lateritic substrate
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_wheeled \
  surface_depth=surface_depth_m \
  sublayer_bc=600 \
  output=wapc_risk_gravel \
  output_bearing=wapc_bc_gravel
```

### 8. Maximum-passes output map

``` sh
# How many MBTs can cross before soil becomes impassable per pixel?
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  n_vehicles=1 \
  output=mbt_risk \
  output_bearing=mbt_bc \
  output_passes=mbt_max_passes

d.rast map=mbt_max_passes
```

### 9. All spectral indicator maps

``` sh
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  output=apc_risk \
  output_prefix=trafic_indicators \
  -m
# Produces: trafic_indicators_ndvi, trafic_indicators_ndwi,
#           trafic_indicators_aloh_2200, trafic_indicators_clay_activity, ...
```

### 10. Info mode — sensor coverage and vehicle pressure only (no processing)

``` sh
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=dummy \
  -i
```

### 11. Inpaint vegetation-masked pixels (laplace)

``` sh
# Fill inside-swath vegetation / water pixels with Laplace harmonic diffusion.
# Outside-swath no-data areas are preserved unchanged.
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=mbt_risk_filled \
  output_bearing=mbt_bc \
  fill_method=laplace

# Same with Navier-Stokes for large forested patches (needs opencv-python)
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=mbt_risk_filled_ns \
  output_bearing=mbt_bc \
  fill_method=ns
```

The *output_bearing* map must be specified alongside *fill_method*: the module uses it to determine the sensor swath boundary, ensuring only inside-swath vegetation pixels are inpainted.

### 12. Vehicle load states — three weight maps from one preset

Use *weight_mode* to map best-case, typical, and worst-case ground pressure for the same platform. Useful for route classification where the vehicle load state is uncertain.

``` sh
# Three bearing-capacity maps for M1A2 SEPv3:
#   full  = combat-loaded (66,000 kg, ~111 kPa track pressure)
#   half  = operational resupply margin (63,000 kg)
#   empty = ferry/recovery (60,000 kg, ~101 kPa)
for MODE in full half empty; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=m1a2_sep \
    weight_mode=${MODE} \
    output=m1a2_risk_${MODE} \
    output_bearing=m1a2_bc_${MODE}
done
```

For wheeled vehicles with *contact_model* = `schmid` the pressure difference between `full` and `empty` is proportional to √(W<sub>full</sub>/W<sub>empty</sub>). For tracked vehicles it is proportional to W<sub>full</sub>/W<sub>empty</sub>.

### 13. CTIS tire inflation — Stryker across soft terrain

A CTIS-equipped vehicle can deploy with reduced inflation pressure on soft ground, trading rolling resistance for a larger contact footprint and lower ground pressure. Three maps show the full trafficability envelope.

``` sh
# Stryker M1126: pressure envelope from mud setting to road setting
# contact_model=inflation: P_ground ≈ p_inflation (Freitag 1965)
for MODE in low mid high; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=stryker \
    tire_pressure=${MODE} \
    contact_model=inflation \
    output=stryker_risk_${MODE} \
    output_bearing=stryker_bc
done
# low  → P = 150 kPa, A = 0.83 m²  (mud/soft ground optimised)
# mid  → P = 280 kPa, A = 0.67 m²  (standard cross-country)
# high → P = 420 kPa, A = 0.45 m²  (road — not suitable for soft soil)

# Non-CTIS vehicle: tire_pressure=low raises a fatal error
# Use tire_pressure=mid (default) or supply an explicit inflation_pressure
i.hyper.traficability \
  input=ref \
  vehicle_preset=hmmwv \
  tire_pressure=mid \
  output=hmmwv_risk \
  output_bearing=hmmwv_bc
```

### 14. Load-dependent contact model (Schmid) — JLTV weight spectrum

The Schmid (1995) model computes tire deflection from wheel load and tire stiffness: δ = F<sub>z</sub>/K<sub>t</sub>. Contact area and ground pressure both depend on weight, making the model fully responsive to *weight_mode*. Recommended when the load state is a key uncertainty.

``` sh
# JLTV: load-dependent pressure across all three load states
# K_t preset value: 350,000 N/m (estimated)
for MODE in full half empty; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=jltv \
    weight_mode=${MODE} \
    contact_model=schmid \
    output=jltv_risk_schmid_${MODE} \
    output_bearing=jltv_bc_${MODE}
done
# full  (6,350 kg): δ ≈ 44 mm, P ≈ 278 kPa
# half  (5,275 kg): δ ≈ 36 mm, P ≈ 254 kPa
# empty (4,200 kg): δ ≈ 29 mm, P ≈ 226 kPa

# Override preset K_t with a measured or published value
i.hyper.traficability \
  input=ref \
  vehicle_preset=jltv \
  weight_mode=full \
  contact_model=schmid \
  tire_stiffness=420000 \
  output=jltv_risk_schmid_kt420 \
  output_bearing=jltv_bc_kt420
```

### 15. Combined: CTIS + load state + contact model

Combining all three options gives a complete pressure envelope. Example: Boxer IFV (36 t full / 28 t empty) crossing a suspected clay valley — test both worst-case load (full) on muddy terrain (CTIS low) and recovery load (empty) on standard ground:

``` sh
# Boxer full load, CTIS mud setting — worst-case pressure on soft ground
i.hyper.traficability \
  input=ref \
  vehicle_preset=boxer \
  weight_mode=full \
  tire_pressure=low \
  contact_model=inflation \
  output=boxer_risk_full_mud \
  output_bearing=boxer_bc_full_mud

# Boxer empty load, CTIS standard — recovery / ferry scenario
i.hyper.traficability \
  input=ref \
  vehicle_preset=boxer \
  weight_mode=empty \
  tire_pressure=mid \
  contact_model=inflation \
  output=boxer_risk_empty_mid \
  output_bearing=boxer_bc_empty_mid

# Schmid load-dependent model — compare with inflation model
i.hyper.traficability \
  input=ref \
  vehicle_preset=boxer \
  weight_mode=full \
  contact_model=schmid \
  output=boxer_risk_schmid_full \
  output_bearing=boxer_bc_schmid_full
# full (36,000 kg): δ ≈ 63 mm/wheel, P ≈ 437 kPa  (vs. 150 kPa CTIS-low inflation)
# Note: schmid gives hard-surface estimate; inflation model is correct for soft soil
```

**Model selection guide:**

- Use `inflation` for soft deformable ground (clay, mud, sand) — the tyre equilibrates and P = p<sub>inflation</sub>. Pair with *tire_pressure=low* for CTIS vehicles to get the best-case soft-ground pressure.
- Use `geometric` when inflation data are absent (non-standard vehicles) or as a conservative hard-surface baseline.
- Use `schmid` when you need load-sensitive pressure estimates across multiple *weight_mode* states — particularly for heavier vehicles where the full/empty weight difference is large (e.g. Puma Level A 31.5 t vs. Level E 43 t).

## REFERENCES

- Bekker M.G. (1956). *Theory of Land Locomotion.* University of Michigan Press, Ann Arbor.
- Bekker M.G. (1960). *Off-the-Road Locomotion.* University of Michigan Press, Ann Arbor.
- Bekker M.G. (1969). *Introduction to Terrain-Vehicle Systems.* University of Michigan Press.
- Ben-Dor E. & Banin A. (1995). Near-infrared analysis as a rapid method to simultaneously evaluate several soil properties. *Soil Science Society of America Journal*, 59(2), 364–372.
- Chabrillat S., Goetz A.F.H., Krosley L. & Olsen H.W. (2002). Use of hyperspectral images in the identification and mapping of expansive clay soils and the role of spatial resolution. *Remote Sensing of Environment*, 82(2–3), 431–445.
- Clark R.N., King T.V.V., Klejwa M. & Swayze G.A. (1990). High spectral resolution reflectance spectroscopy of minerals. *Journal of Geophysical Research: Solid Earth*, 95(B8), 12653–12680.
- Freitag D.R. (1966). *Wheel factors and the prediction of traction and cross-country mobility.* WES Technical Report 3-726. US Army Corps of Engineers.
- Hengl T. et al. (2017). SoilGrids250m: Global gridded soil information based on machine learning. *PLOS ONE*, 12(2), e0169748.
- Hunt G.R. (1977). Spectral signatures of particulate minerals in the visible and near infrared. *Geophysics*, 42(3), 501–513.
- Karafiath L.L. & Nowatzki E.A. (1978). *Soil Mechanics for Off-Road Vehicle Engineering.* Trans Tech Publications, Clausthal. ISBN 0-87849-012-9.
- McFeeters S.K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. *International Journal of Remote Sensing*, 17(7), 1425–1432.
- Meyerhof G.G. & Hanna A.M. (1978). Ultimate bearing capacity of foundations on layered soils under inclined load. *Canadian Geotechnical Journal*, 15(4), 565–572.
- NATO STANAG 4036 (2002, 3rd ed.). *Loads and Tie-Down Provisions in Military Vehicles.* Annex B: MMP calculation and vehicle pressure classification. NATO Standardization Office.
- Nuttall C.J. (1976). *A Review of Trafficability Studies at WES 1942–1976.* DTIC ADA038065. US Army Waterways Experiment Station, Vicksburg.
- Peiret A., Sandu C., Untaroiu C. & Sandu A. (2018). Simulation techniques for off-road vehicle dynamics on soft soil. *Proc. 16th ISTVS Conference*, Budapest.
- Li H. (2013). *Computation of Vehicle–Terrain Interaction for Real-Time Off-Road Vehicle Simulation.* PhD thesis, University of Manitoba. \[eq. 2.41: load-dependent deflection δ = F<sub>z</sub>/K<sub>t</sub>\]
- Rowland D. (1972). Tracked vehicle ground pressure and its effect on soft ground performance. *Journal of Terramechanics*, 9(1), 151–194.
- Schmid I.C. (1995). Interaction of vehicle and terrain — results from 10 years research at IKK. *Journal of Terramechanics*, 32(1), 3–26.
- Saarilahti M. (2002). *Soil Interaction Model.* ECOWOOD FAIR-CT97-3081, University of Helsinki.
- Stenberg B., Viscarra Rossel R.A., Mouazen A.M. & Wetterlind J. (2010). Visible and near infrared spectroscopy in soil science. *Advances in Agronomy*, 107, 163–215.
- Terzaghi K. (1943). *Theoretical Soil Mechanics.* John Wiley & Sons, New York.
- Turnage G.W. & Freitag D.R. (1979). *Methodology for predicting vehicle cross-country performance.* WES Miscellaneous Paper GL-79-17. DTIC ADA087226. US Army Corps of Engineers.
- US Department of the Army (1990). *FM 5-33: Terrain Analysis.* Headquarters, Department of the Army, Washington DC.
- Wong J.Y. (2010). *Terramechanics and Off-Road Vehicle Engineering*, 2nd ed. Elsevier, Oxford.

## SEE ALSO

[i.hyper.geology](i.hyper.geology.html), [i.hyper.indices](i.hyper.indices.html), [i.hyper.albedo](i.hyper.albedo.html)

## AUTHORS

GRASS Development Team

<!-- source: i.hyper.traficability.md -->

## MODULE OVERVIEW

<img src="doc/module_diagram.png" style="max-width:100%; border:1px solid #ccc; padding:4px;" alt="i.hyper.traficability — inputs, pipeline, and outputs" />

Dashed boxes and arrows indicate optional paths activated by *surface_depth*, *n_vehicles \> 1*, *fill_method*, or the *-m* flag. Solid paths are always executed.

## DESCRIPTION

*i.hyper.traficability* assesses the risk of a vehicle sinking into soft ground by combining (a) the vehicle's computed ground contact pressure with (b) a pixel-wise soil bearing capacity estimated from hyperspectral imagery.

The module takes a hyperspectral 3D raster (L2 surface reflectance, typically produced by [i.hyper.import](i.hyper.import.html)) and vehicle parameters as input. It produces a 4-class trafficability risk map together with optional continuous bearing-capacity, clay-content, moisture-index, and maximum-convoy-passes maps.

51 named vehicle presets span all major nations and categories (MBT, IFV, tracked APC, wheeled 8×8 APC, wheeled light 4×4). Three load states (*weight_mode*), three CTIS inflation levels (*tire_pressure*), and three tire contact-area models (*contact_model*) allow the full pressure spectrum of any platform to be mapped. Convoy effects (pass-count bearing capacity degradation), layered soil (soft overburden over a stiffer substrate), and inpainting of vegetation/water masked pixels are all supported.

*i.hyper.traficability* is part of the **i.hyper** module family for hyperspectral data analysis in GRASS GIS.

## VEHICLE MODEL

### Vehicle presets and load states

The *vehicle_preset* option selects a named platform (51 presets covering all major categories and nations). Three further options refine the computed ground pressure:

#### weight_mode — load state

| weight_mode      | Weight used                                                        | Intended use                                         |
|------------------|--------------------------------------------------------------------|------------------------------------------------------|
| `full` (default) | Maximum combat weight: full ammo, add-on armour, full fuel, crew   | Worst-case planning; forward assault                 |
| `half`           | Midpoint between empty and full weight (50% of payload above hull) | Typical operational resupply margin; convoy movement |
| `empty`          | Dry/hull weight: no ammo, no troops, minimum fuel                  | Ferry or recovery planning; best-case trafficability |

For tracked vehicles P ∝ W (linear), so the three modes span a pressure range of roughly ±5–10%. For wheeled vehicles using *contact_model* = `schmid`, P ∝ √W, producing a narrower but still meaningful range.

#### tire_pressure — CTIS inflation state (wheeled CTIS presets only)

A Central Tire Inflation System (CTIS) allows the crew to adjust tire inflation pressure while moving, optimising the contact area for the current terrain. 14 wheeled presets are CTIS-equipped; the remaining 8 have fixed inflation.

| tire_pressure   | Inflation level                 | Effect                                                                     | Terrain                        |
|-----------------|---------------------------------|----------------------------------------------------------------------------|--------------------------------|
| `low`           | Minimum inflation pressure      | Largest contact area; lowest ground pressure; maximum traction             | Soft mud, sand, boggy ground   |
| `mid` (default) | Standard cross-country pressure | Balanced contact area and rolling resistance                               | Mixed / off-road cross-country |
| `high`          | Maximum inflation pressure      | Smallest contact area; highest ground pressure; minimum rolling resistance | Paved road / hard surface      |

**Capability guard:** using `tire_pressure=low` or `high` with a non-CTIS preset raises a fatal error. Use `tire_pressure=mid` (default) or supply an explicit *inflation_pressure* value for non-CTIS vehicles. An explicit *inflation_pressure* option always overrides *tire_pressure*.

**CTIS-equipped presets:** `stryker`, `boxer`, `vbci`, `piranha5`, `patria_amv`, `btr82a`, `btr90`, `zbl09`, `jltv`, `matv`, `dingo2`, `eagle5`, `pvp`, `foxhound`.

**Fixed-inflation presets (no CTIS):** `hmmwv`, `vbl`, `jackal2`, `tigr`, `rg31_nyala`, `casspir`, `apc_wheeled` (generic), `light_wheeled` (generic).

Individual geometry options (*track_width*, *weight*, etc.) override preset values when provided alongside a preset.

#### Generic class presets (backward-compatible)

| Preset          | Type      | Full (kg) | Empty (kg) | Contact geometry                         | P_full (kPa) | Representative platforms                |
|-----------------|-----------|-----------|------------|------------------------------------------|--------------|-----------------------------------------|
| `mbt_tracked`   | track     | 62,000    | 57,000     | 2 × 0.635 m × 4.8 m                      | ~100         | Leclerc, M1A2 Abrams, Leopard 2A6       |
| `apc_tracked`   | track     | 15,000    | 12,000     | 2 × 0.45 m × 2.8 m                       | ~58          | AMX-10P, M113, BMP-2, CV90              |
| `apc_wheeled`   | wheel 8×8 | 22,000    | 17,000     | 8 tires, 1.05 m × 0.395 m, 380 kPa infl. | ~380         | VBCI, Stryker M1126, Boxer, Piranha V   |
| `light_wheeled` | wheel 4×4 | 7,500     | 5,500      | 4 tires, 0.90 m × 0.335 m, 290 kPa infl. | ~290         | Panhard VBL, JLTV, RG-31 Nyala, Dingo 2 |

#### Specific platform presets — Main Battle Tanks

| Preset key    | Platform         | Nation | Full (kg) | Empty (kg) | Track b × L (m) | P_full (kPa) |
|---------------|------------------|--------|-----------|------------|-----------------|--------------|
| `m1a1_abrams` | M1A1 Abrams      | US     | 57,154    | 54,000     | 0.635 × 4.58    | 96           |
| `m1a2_sep`    | M1A2 SEPv3       | US     | 66,000    | 60,000     | 0.635 × 4.58    | 111          |
| `leopard2a6`  | Leopard 2A6      | DE     | 62,500    | 59,000     | 0.635 × 4.56    | 106          |
| `leopard2a7`  | Leopard 2A7+     | DE     | 68,000    | 59,000     | 0.635 × 4.56    | 115 ⚠        |
| `leclerc`     | Leclerc          | FR     | 56,700    | 54,000     | 0.635 × 4.80    | 91           |
| `challenger2` | Challenger 2     | GB     | 62,500    | 59,000     | 0.610 × 4.50    | 112          |
| `challenger3` | Challenger 3     | GB     | 66,000    | 59,000     | 0.610 × 4.50    | 118 ⚠        |
| `t72b3`       | T-72B3           | RU     | 46,000    | 41,500     | 0.580 × 4.37    | 89           |
| `t80bvm`      | T-80BVM          | RU     | 46,000    | 42,000     | 0.580 × 4.37    | 89           |
| `t90m`        | T-90M Proryv     | RU     | 48,000    | 43,000     | 0.580 × 4.37    | 93           |
| `type99a`     | Type 99A         | CN     | 58,000    | 53,000     | 0.635 × 4.44    | 101 ⚠        |
| `type96b`     | Type 96B         | CN     | 42,000    | 38,000     | 0.580 × 4.20    | 85 ⚠         |
| `merkava4`    | Merkava Mk4      | IL     | 65,000    | 60,000     | 0.650 × 4.80    | 102          |
| `k2_panther`  | K2 Black Panther | KR     | 55,000    | 51,000     | 0.635 × 4.40    | 97           |
| `type10`      | Type 10          | JP     | 48,000    | 44,000     | 0.550 × 3.70    | 116          |
| `type90`      | Type 90          | JP     | 50,200    | 46,000     | 0.600 × 4.00    | 103          |

#### Specific platform presets — IFV / APC tracked

| Preset key     | Platform           | Nation | Full (kg) | Empty (kg) | Track b × L (m) | P_full (kPa) |
|----------------|--------------------|--------|-----------|------------|-----------------|--------------|
| `m2a3_bradley` | M2A3 Bradley       | US     | 32,000    | 27,500     | 0.533 × 3.70    | 80           |
| `m113a3`       | M113A3             | US     | 11,200    | 8,600      | 0.381 × 2.70    | 53           |
| `puma_base`    | Puma IFV (Level A) | DE     | 31,500    | 29,000     | 0.490 × 3.70    | 85           |
| `puma_full`    | Puma IFV (Level E) | DE     | 43,000    | 29,000     | 0.490 × 3.70    | 116          |
| `marder1a5`    | Marder 1A5         | DE     | 28,200    | 25,000     | 0.450 × 3.40    | 90           |
| `amx10p`       | AMX-10P            | FR     | 14,200    | 11,800     | 0.400 × 3.00    | 58           |
| `bmp3`         | BMP-3              | RU     | 22,700    | 18,700     | 0.380 × 3.50    | 84           |
| `zbd04a`       | ZBD-04A            | CN     | 26,500    | 22,000     | 0.450 × 3.50    | 83 ⚠         |
| `cv9035`       | CV9035             | SE     | 35,000    | 30,000     | 0.500 × 3.70    | 93           |
| `namer`        | Namer              | IL     | 60,000    | 56,000     | 0.640 × 4.60    | 100          |
| `as21`         | AS21 Redback       | KR     | 42,000    | 35,000     | 0.560 × 4.00    | 92 ⚠         |

#### Specific platform presets — Wheeled APC / IFV 8×8

All 8×8 presets are CTIS-equipped. Inflation columns: low = mud/soft, mid = cross-country (default), high = road. K<sub>t</sub> values are estimated (³) and used with *contact_model* = `schmid`.

| Preset key   | Platform      | Nation | Full (kg) | Empty (kg) | Tires (n × d × b m) | p<sub>low</sub> (kPa) | p<sub>mid</sub> (kPa) | p<sub>high</sub> (kPa) | K<sub>t</sub>³ (kN/m) |
|--------------|---------------|--------|-----------|------------|---------------------|-----------------------|-----------------------|------------------------|-----------------------|
| `stryker`    | Stryker M1126 | US     | 19,100    | 15,100     | 8 × 1.07 × 0.395    | 150                   | 280                   | 420                    | 500                   |
| `boxer`      | Boxer IFV     | DE     | 36,000    | 28,000     | 8 × 1.09 × 0.378    | 150                   | 350                   | 450                    | 700                   |
| `vbci`       | VBCI          | FR     | 25,000    | 19,000     | 8 × 1.04 × 0.335    | 130                   | 280                   | 400                    | 550                   |
| `piranha5`   | Piranha V     | CH     | 30,000    | 23,000     | 8 × 1.07 × 0.395    | 150                   | 320                   | 420                    | 600                   |
| `patria_amv` | Patria AMV    | FI     | 26,000    | 18,000     | 8 × 1.09 × 0.378    | 120                   | 300                   | 420                    | 560                   |
| `btr82a`     | BTR-82A       | RU     | 14,500    | 11,500     | 8 × 0.97 × 0.330    | 80                    | 200                   | 310                    | 400                   |
| `btr90`      | BTR-90        | RU     | 20,000    | 16,000     | 8 × 1.00 × 0.355    | 100                   | 240                   | 360                    | 480 ⚠                 |
| `zbl09`      | ZBL-09        | CN     | 21,000    | 16,000     | 8 × 1.00 × 0.355    | 100                   | 250                   | 360                    | 490 ⚠                 |

#### Specific platform presets — Light wheeled 4×4

CTIS = Central Tire Inflation System fitted as standard. For CTIS=Yes, three inflation levels are available via *tire_pressure*. For CTIS=No, a single fixed inflation pressure is used (*tire_pressure=mid* only; `low` or `high` will raise a fatal error). K<sub>t</sub> values are estimated (³).

| Preset key   | Platform        | Nation | Full (kg) | Empty (kg) | Tires (n × d × b m) | CTIS | p<sub>low</sub> (kPa) | p<sub>mid</sub> (kPa) | p<sub>high</sub> (kPa) | K<sub>t</sub>³ (kN/m) |
|--------------|-----------------|--------|-----------|------------|---------------------|------|-----------------------|-----------------------|------------------------|-----------------------|
| `jltv`       | JLTV (Oshkosh)  | US     | 6,350     | 4,200      | 4 × 0.86 × 0.285    | Yes  | 80                    | 170                   | 240                    | 350                   |
| `hmmwv`      | HMMWV           | US     | 4,670     | 3,200      | 4 × 0.94 × 0.318    | No   | — fixed 220 —         |                       |                        | 300                   |
| `matv`       | M-ATV           | US     | 14,700    | 11,000     | 4 × 1.168 × 0.381   | Yes  | 80                    | 200                   | 350                    | 550                   |
| `dingo2`     | Dingo 2         | DE     | 12,600    | 9,800      | 4 × 1.07 × 0.365    | Yes  | 100                   | 200                   | 280                    | 520                   |
| `eagle5`     | Eagle V         | CH     | 13,000    | 10,000     | 4 × 1.07 × 0.365    | Yes  | 100                   | 200                   | 280                    | 530                   |
| `vbl`        | Panhard VBL     | FR     | 3,500     | 2,800      | 4 × 0.75 × 0.280    | No   | — fixed 220 —         |                       |                        | 220                   |
| `pvp`        | PVP Arquus      | FR     | 6,700     | 5,200      | 4 × 0.78 × 0.285    | Yes  | 80                    | 180                   | 240                    | 340                   |
| `jackal2`    | Jackal 2        | GB     | 7,000     | 5,500      | 4 × 0.78 × 0.318    | No   | — fixed 250 —         |                       |                        | 360                   |
| `foxhound`   | Foxhound (LPPV) | GB     | 7,500     | 5,800      | 4 × 0.82 × 0.315    | Yes  | 100                   | 200                   | 280                    | 390                   |
| `tigr`       | GAZ Tigr        | RU     | 5,500     | 4,200      | 4 × 0.74 × 0.235    | No   | — fixed 220 —         |                       |                        | 280                   |
| `rg31_nyala` | RG-31 Nyala     | ZA     | 9,000     | 6,500      | 4 × 1.07 × 0.395    | No   | — fixed 350 —         |                       |                        | 440                   |
| `casspir`    | Casspir Mk6     | ZA     | 12,580    | 9,200      | 4 × 1.07 × 0.395    | No   | — fixed 280 —         |                       |                        | 520                   |

⚠ = estimated from class analogue or hull-photo geometry; treat as ±5–10%. Sources: Jane's IHS (public summaries), GlobalSecurity.org, manufacturer datasheets, BTVT.info (Russian vehicles).

**Note:** wheeled vehicles have 3–5× higher contact pressure than a tracked APC of similar weight, making them significantly more vulnerable on soft clay soils despite their lower mass.

### Ground pressure computation — tracked vehicle

```
A_contact = 2 × track_length × track_width   [m²]
P = W × g / A_contact                         [Pa → kPa]
```

where L is the ground-contact length per track (m), b the track width (m), W the vehicle weight (kg), and g = 9.81 m/s².

### Ground pressure computation — wheeled vehicles (contact_model)

Three models are available, selected by *contact_model*:

| contact_model         | Formula                                                                 | Reference                     | Use case                                                               |
|-----------------------|-------------------------------------------------------------------------|-------------------------------|------------------------------------------------------------------------|
| `inflation` (default) | A = W×g / p<sub>i</sub> ; P ≈ p<sub>i</sub>                             | Freitag 1965; WES standard    | Soft deformable ground; P equals inflation pressure regardless of load |
| `geometric`           | δ = 0.15×d ; A<sub>wheel</sub> = (π/4)×b×sqrt(d×δ)                      | Bekker 1960                   | Load-independent area; conservative; no inflation data needed          |
| `schmid`              | δ = F<sub>z</sub>/K<sub>t</sub> ; A<sub>wheel</sub> = (π/4)×b×sqrt(d×δ) | Schmid 1995; Li 2013 eq. 2.41 | Load-dependent deflection and pressure; requires K<sub>t</sub>         |

#### Inflation model

```
A_total  = W × g / p_i   [m²]
P_ground = p_i             [kPa]
```

Deformable ground: the tire flattens until internal pressure and contact pressure equilibrate (Bekker 1960, Schuring 1968). Recommended for wheeled vehicles on soft soils and for CTIS-equipped presets.

#### Geometric model (Bekker 1960)

```
A_wheel = (π/4) × tire_width × sqrt(tire_diameter × 0.15 × tire_diameter)
A_total = n_wheels × A_wheel
P = W × g / A_total
```

#### Schmid load-dependent model (Schmid 1995 / Li 2013)

```
F_z     = W × g / n_wheels               [N per wheel]
δ       = F_z / K_t                        [m deflection]
A_wheel = (π/4) × tire_width × sqrt(tire_diameter × δ)
A_total = n_wheels × A_wheel
P       = W × g / A_total
```

K<sub>t</sub> is the tire vertical stiffness in N/m, supplied via *tire_stiffness* or the preset's *tire_stiffness_npm* field (estimated values; marked ³ in preset tables). Contact area and pressure both depend on load, making this model responsive to *weight_mode*. Typical military tire K<sub>t</sub> values:

| Vehicle class                           | K<sub>t</sub> range (N/m) |
|-----------------------------------------|---------------------------|
| Light 4×4 (\<5 t, VBL/Tigr size)        | 200,000–300,000           |
| Light CTIS 4×4 (HMMWV/JLTV size)        | 300,000–450,000           |
| Heavy protected 4×4 MRAP (M-ATV/Dingo2) | 450,000–600,000           |
| Wheeled 8×8 APC (Stryker/BTR class)     | 400,000–600,000           |
| Heavy 8×8 IFV (Boxer/Piranha class)     | 600,000–800,000           |

## SPECTRAL SOIL INDICATORS

All indicators are computed per-pixel from the hyperspectral reflectance cube using band depths or ratios at diagnostic wavelengths:

| Indicator         | Wavelengths (nm)   | Physical meaning                                                      |
|-------------------|--------------------|-----------------------------------------------------------------------|
| free_water_970    | 920 / 970 / 1020   | Liquid water in soil pores (O-H combination; Hunt 1977)               |
| clay_water_1450   | 1380 / 1450 / 1520 | Clay-adsorbed and interlayer water (1st O-H overtone; Ben-Dor 1995)   |
| liquid_water_1900 | 1800 / 1900 / 2000 | Bulk liquid water (H-O-H combination; Hunt 1977)                      |
| moisture_total    | composite          | Weighted moisture index (0–1): 0.35×970nm + 0.25×1450nm + 0.40×1900nm |
| aloh_2200         | 2100 / 2200 / 2280 | Al-OH band depth → kaolinite, illite, muscovite content               |
| aloh_position     | 2165 / 2220        | Ratio \>1 = kaolinite; \<1 = illite/smectite (expansive)              |
| smectite_2210     | 2185 / 2210 / 2240 | Smectite/montmorillonite absorption (broad single feature)            |
| mgoh_2320         | 2250 / 2320 / 2400 | Mg-OH band depth → smectite (expansive), chlorite                     |
| clay_total        | composite          | Clay content proxy (0–1): min(1, 4×aloh_2200 + 2×mgoh_2320)           |
| clay_activity     | composite          | Expansive-clay fraction (0–1): smectite + Mg-OH + illite signal       |
| ndvi              | 678 / 800          | Vegetation mask: NDVI \> 0.40 → class 0 (masked)                      |
| ndwi              | 560 / 860          | Surface water (McFeeters 1996): \>0.05 → BC = 3 kPa; \>0.20 → class 0 |

## BEARING CAPACITY MODEL

### Single-vehicle spectral model

The model estimates soil bearing capacity from spectral proxies using a Bekker-Wong inspired formulation calibrated to field ranges (Saarilahti 2002; Wong 2010).

#### Dry bearing capacity (C<sub>p</sub> = clay fraction, A<sub>s</sub> = expansive clay fraction)

```
BC_dry = 300 − 200 × C_p − 30 × C_p × A_s   [kPa]
```

End members: rock/sand = 300 kPa; pure kaolinite = 100 kPa; pure smectite = 70 kPa.

#### Moisture reduction (M = moisture index 0–1)

```
factor_kaolinite = (1 − M)^1.5    (low sensitivity; RI ≈ 1.3)
factor_smectite  = (1 − M)^3.0    (high sensitivity; RI ≈ 1.7)
factor = A_s × factor_smectite + (1 − A_s) × factor_kaolinite
BC = max(3.0, BC_dry × factor)
```

The Remolding Index (RI) exponents are derived from WES empirical data (Freitag 1966; Nuttall 1976). Smectite clays (high plasticity index) lose strength much faster with increasing moisture than kaolinite clays.

#### Surface water override

NDWI \> 0.05 → BC = 3 kPa (standing water / saturated surface)

### Two-layer model (optional surface_depth input)

When a *surface_depth* raster is provided, a Meyerhof-Hanna (1978) punch-through correction is applied to account for soft overburden over a stiffer (or softer) substrate.

#### Critical depth

```
H_crit = 0.5 × sqrt(contact_area_m2)
```

For the canonical presets:

| Preset        | Contact area (m²) | H_crit (m) |
|---------------|-------------------|------------|
| mbt_tracked   | 6.10              | 1.24       |
| apc_tracked   | 2.52              | 0.79       |
| apc_wheeled   | 0.57              | 0.38       |
| light_wheeled | 0.26              | 0.25       |

Wheeled vehicles have small contact areas and therefore very shallow critical depths. Even a 25 cm dry surface crust over saturated plastic clay provides no substrate benefit for a light 4×4 vehicle.

#### Composite bearing capacity

```
If H < H_crit:
  BC_composite = BC_surface + (BC_sublayer − BC_surface) × (1 − H/H_crit)²
If H ≥ H_crit:
  BC_composite = BC_surface   (substrate unreachable)
```

When *sublayer_bc* \< BC_surface (e.g. desiccated crust over saturated clay beneath), BC_composite is correctly *reduced* below the spectral surface estimate.

#### Sublayer type priors (kPa)

| sublayer_type | BC_sublayer (kPa) | Example                                            |
|---------------|-------------------|----------------------------------------------------|
| rock          | 2000              | Granite, basalt, limestone                         |
| gravel        | 800               | Dense gravel, cobble                               |
| hard          | 400               | Dense sand, laterite, stiff gravel                 |
| moderate      | 200               | Medium-dense sand, moderately stiff clay (default) |
| fine          | 80                | Loose sand, soft silt                              |
| clay          | 30                | Soft to medium plastic clay                        |

Sources: Terzaghi (1943) Table 4-1; US Army FM 3-34.170 Table B-3 (USCS soil classes).

### Convoy pass-count degradation (optional n_vehicles \> 1)

When *n_vehicles* \> 1 and *movement_mode* =  `column`, a per-pixel bearing capacity reduction is applied following WES empirical pass-count data (Turnage & Freitag 1979; Nuttall 1976):

```
k_remold = 0.05 + 0.10 × clay_activity   [per-pixel, spectral]
f_pass   = max(0.20, 1 − k_remold × ln(N_eff))
BC_column = BC_spectral × f_pass          (clamped to BC ≥ 3 kPa)
```

where N_eff = n_vehicles for column mode (all vehicles follow the same rut).

*k_remold* ranges from 0.05 (kaolinite, low plasticity) to 0.15 (smectite, high plasticity). For a company column (14 vehicles) on smectite-dominated soil, BC may drop to ~55% of its undisturbed value. For a battalion column (60 vehicles), BC may drop to ~30–40%.

In `dispersed` or `single` mode, no degradation is applied (N_eff = 1, no track overlap).

### Reference bearing capacity values

| Soil condition             | Approx. BC (kPa) |
|----------------------------|------------------|
| Rock / dry gravel-sand     | \> 200           |
| Dry loam / kaolinite clay  | 80 – 200         |
| Moist kaolinite clay       | 40 – 80          |
| Wet clay / illite-smectite | 15 – 40          |
| Saturated smectite mud     | 5 – 15           |
| Standing water / peat      | \< 5             |

## RISK CLASSIFICATION

| Class | Label      | Condition (P = vehicle pressure, BC = effective bearing capacity)                                                                                                                                                            |
|-------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0     | Masked     | NDVI \> 0.40 (vegetation) or NDWI \> 0.20 (open water) — or outside the sensor swath (no data). When *fill_method* is active, inside-swath class-0 pixels are replaced by interpolated values (see MASKED PIXEL INPAINTING). |
| 1     | Low risk   | P/BC \< 0.30 — large safety margin, multiple passes possible                                                                                                                                                                 |
| 2     | Caution    | 0.30 ≤ P/BC \< 0.70 — approaching bearing limit                                                                                                                                                                              |
| 3     | High risk  | 0.70 ≤ P/BC \< 1.00 — sinkage probable; avoid or use engineering support                                                                                                                                                     |
| 4     | Impassable | P/BC ≥ 1.00 — bearing capacity exceeded; vehicle will sink                                                                                                                                                                   |

## MASKED PIXEL INPAINTING (fill_method)

By default the risk map stores category 0 for all pixels where the soil surface is obscured by vegetation (NDVI \> 0.40) or open water (NDWI \> 0.20). The *fill_method* option replaces **inside-swath** class-0 pixels with values interpolated from the surrounding valid soil pixels. Pixels outside the sensor swath (no hyperspectral data) are never modified.

The swath boundary is inferred from the bearing capacity map: null BC cells mark the outside-swath footprint. Outside-swath pixels are temporarily set to the mean of valid soil values during inpainting so they act as neutral Dirichlet boundary conditions and do not pull the solution toward zero at the image edge.

Four algorithms are available:

| fill_method | Algorithm                                                                                                                                                           | Physical analogy                        | Dependencies                                    |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|-------------------------------------------------|
| `laplace`   | Harmonic diffusion — solve Laplace PDE (∇²u = 0) as a sparse linear system over the masked region (Dirichlet BCs at valid pixels)                                   | Electrostatics / heat equilibration     | scipy (standard)                                |
| `dct`       | Gerchberg-Saxton POCS in the DCT domain: iterate DCT → truncate weak spectral components → IDCT → restore known pixels (200 iterations, top 60% of DCT energy kept) | Holographic optics / compressed sensing | scipy (standard)                                |
| `fmm`       | Fast Marching Method: wavefront propagation inward from the mask boundary, filling each pixel with a distance-weighted average of boundary values                   | Robot path-planning / geodesic distance | scikit-fmm (falls back to laplace if absent)    |
| `ns`        | Navier-Stokes isophote propagation: diffuses image gradient (isophotes) into the hole, preserving edge structure                                                    | Computational fluid dynamics            | opencv-python (falls back to laplace if absent) |

**Which method to choose:**

- `laplace`: fastest, smooth, appropriate when vegetation patches are small relative to surrounding soil variability. No extra dependencies.
- `dct`: good for large homogeneous regions; may over-smooth fine spatial structure. No extra dependencies.
- `fmm`: follows the spatial gradient direction of boundary pixels inward; preserves linear features (roads, ridges) better than laplace near patch edges.
- `ns`: highest structural fidelity for large irregular patches; slowest; best for scenes with strong spatial gradients beneath the vegetation canopy.

**What is NOT inpainted:**

- Bearing capacity (*output_bearing*): outside-swath null cells remain null; no inpainting is applied.
- Maximum passes (*output_passes*): value 0 is ambiguous (impassable soil vs. no-data), so no inpainting is applied.
- Clay and moisture index maps: these have no categorical vegetation mask; no inpainting is applied.

## OUTPUTS

| Option             | Content                                                                                                                  | Units / range      |
|--------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------|
| output             | Trafficability risk class (required). With fill_method, inside-swath class-0 pixels are replaced by interpolated values. | integer 0–4        |
| output_bearing     | Effective soil bearing capacity                                                                                          | kPa, float, 3–300+ |
| output_clay        | Clay content index                                                                                                       | float 0–1          |
| output_moisture    | Soil moisture index                                                                                                      | float 0–1          |
| output_passes      | Max convoy passes before impassable (0 = already impassable, 200 = stable). Requires output_bearing to also be set.      | integer 0–200      |
| output_prefix + -m | All 12 spectral indicator maps                                                                                           | float              |

## NOTES

The bearing capacity model is a first-order spectral approximation calibrated to match published field ranges (Saarilahti 2002; Wong 2010; WES data after Nuttall 1976). It does not replace in-situ geotechnical investigation. Key assumptions and limitations:

- Hyperspectral SWIR analysis probes only the top ~0.1–1 mm of the soil column. Buried wet layers below dry crusts are not detected by the spectral model (Stenberg et al. 2010; Richter et al. 2009).
- Clay-type discrimination (kaolinite vs. smectite) requires SWIR bands covering 2100–2400 nm with adequate SNR.
- Moisture detection requires NIR (970 nm) and/or SWIR (1450, 1900 nm) bands.
- Vegetation-covered areas (NDVI \> 0.40) are assigned class 0. With *fill_method* the inpainted values assume the soil immediately around the vegetation patch continues beneath it — this is geologically plausible but geotechnically unverified.
- For tracked vehicles the model assumes flat, uniform ground-track contact. Actual sinkage on deformable ground depends on Bekker's pressure-sinkage exponent n and moduli k<sub>c</sub>, k<sub>φ</sub>, which require in-situ measurement (Bekker 1960).
- The pass-count degradation model uses a logarithmic approximation of the WES empirical data (Turnage & Freitag 1979). It is calibrated for clay soils; sandy soils degrade more slowly. A minimum residual BC of 20 % is enforced.
- The two-layer model uses the Meyerhof-Hanna (1978) punch-through formula. For H ≫ H_crit, the substrate provides no benefit and BC equals the surface spectral estimate (conservative default when no *surface_depth* input is given).
- Global surface depth data from SoilGrids250m (Hengl et al. 2017) parameter `BDTICM` (depth to bedrock, cm) can be used as a 250 m resolution *surface_depth* input after resampling.

Spectral resolution requirements:

- Full analysis (clay + moisture): VNIR + SWIR 400–2500 nm (e.g. AVIRIS, HyMap, PRISMA, Planet Tanager)
- Clay-only (no moisture): SWIR 2100–2400 nm
- Moisture-only (no clay): NIR/SWIR 900–2000 nm

## EXAMPLES

### 1. Quick start with vehicle preset

```sh
# Tracked main battle tank — one command, preset fills all geometry
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=mbt_risk \
  output_bearing=mbt_bc

# All four canonical vehicle classes
for PRESET in mbt_tracked apc_tracked apc_wheeled light_wheeled; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=${PRESET} \
    output=risk_${PRESET} \
    output_bearing=bc_${PRESET}
done
```

### 2. Custom tracked vehicle (M113 APC)

```sh
i.hyper.traficability \
  input=ref \
  vehicle_type=track \
  weight=11000 \
  track_width=0.381 \
  track_length=2.40 \
  output=m113_risk \
  output_bearing=m113_bc \
  output_clay=m113_clay \
  output_moisture=m113_moisture
```

### 3. Wheeled vehicle with inflation pressure (Stryker 8×8)

```sh
i.hyper.traficability \
  input=ref \
  vehicle_type=wheel \
  weight=16470 \
  n_wheels=8 \
  tire_diameter=1.02 \
  tire_width=0.395 \
  inflation_pressure=380 \
  output=stryker_risk \
  output_bearing=stryker_bc \
  -v
```

### 4. Convoy effect — company column of 14 tracked APCs

```sh
# Single APC (reference)
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  n_vehicles=1 \
  output=apc_risk_single \
  output_bearing=apc_bc_single

# 14-vehicle company column (same track rut — WES pass-count degradation applied)
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  n_vehicles=14 \
  movement_mode=column \
  output=apc_risk_column14 \
  output_bearing=apc_bc_column14 \
  output_passes=apc_passes_column14
```

The output *apc_bc_column14* will show reduced bearing capacity (20–45% reduction on smectite soils). The *apc_passes_column14* map gives the maximum number of convoy passes each pixel can sustain before becoming impassable for this vehicle.

### 5. Dispersed formation (no track overlap)

```sh
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  n_vehicles=30 \
  movement_mode=dispersed \
  output=apc_risk_dispersed
# BC equals single-vehicle case — no degradation applied
```

### 6. Two-layer bearing capacity (shallow soil over rock)

```sh
# Create a constant 0.5 m surface depth raster
r.mapcalc expression="surface_depth_m = 0.5" --overwrite

# APC on thin alluvial crust over laterite/hard substrate
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  surface_depth=surface_depth_m \
  sublayer_type=hard \
  output=apc_risk_2layer \
  output_bearing=apc_bc_2layer
```

Using SoilGrids depth-to-bedrock as surface_depth input (after download and resampling from 250 m to the current region resolution):

```sh
# Resample SoilGrids BDTICM (in cm) to current region, convert to metres
r.resamp.interp input=soilgrids_bdticm_cm output=bdticm_30m method=bilinear
r.mapcalc expression="surface_depth_m = bdticm_30m / 100.0" --overwrite

i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  surface_depth=surface_depth_m \
  sublayer_type=moderate \
  output=mbt_risk_soilgrids \
  output_bearing=mbt_bc_soilgrids
```

### 7. Two-layer with explicit sublayer bearing capacity

```sh
# Soft clay surface (0.8 m) over dense gravel (600 kPa) — lateritic substrate
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_wheeled \
  surface_depth=surface_depth_m \
  sublayer_bc=600 \
  output=wapc_risk_gravel \
  output_bearing=wapc_bc_gravel
```

### 8. Maximum-passes output map

```sh
# How many MBTs can cross before soil becomes impassable per pixel?
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  n_vehicles=1 \
  output=mbt_risk \
  output_bearing=mbt_bc \
  output_passes=mbt_max_passes

d.rast map=mbt_max_passes
```

### 9. All spectral indicator maps

```sh
i.hyper.traficability \
  input=ref \
  vehicle_preset=apc_tracked \
  output=apc_risk \
  output_prefix=trafic_indicators \
  -m
# Produces: trafic_indicators_ndvi, trafic_indicators_ndwi,
#           trafic_indicators_aloh_2200, trafic_indicators_clay_activity, ...
```

### 10. Info mode — sensor coverage and vehicle pressure only (no processing)

```sh
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=dummy \
  -i
```

### 11. Inpaint vegetation-masked pixels (laplace)

```sh
# Fill inside-swath vegetation / water pixels with Laplace harmonic diffusion.
# Outside-swath no-data areas are preserved unchanged.
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=mbt_risk_filled \
  output_bearing=mbt_bc \
  fill_method=laplace

# Same with Navier-Stokes for large forested patches (needs opencv-python)
i.hyper.traficability \
  input=ref \
  vehicle_preset=mbt_tracked \
  output=mbt_risk_filled_ns \
  output_bearing=mbt_bc \
  fill_method=ns
```

The *output_bearing* map must be specified alongside *fill_method*: the module uses it to determine the sensor swath boundary, ensuring only inside-swath vegetation pixels are inpainted.

### 12. Vehicle load states — three weight maps from one preset

Use *weight_mode* to map best-case, typical, and worst-case ground pressure for the same platform. Useful for route classification where the vehicle load state is uncertain.

```sh
# Three bearing-capacity maps for M1A2 SEPv3:
#   full  = combat-loaded (66,000 kg, ~111 kPa track pressure)
#   half  = operational resupply margin (63,000 kg)
#   empty = ferry/recovery (60,000 kg, ~101 kPa)
for MODE in full half empty; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=m1a2_sep \
    weight_mode=${MODE} \
    output=m1a2_risk_${MODE} \
    output_bearing=m1a2_bc_${MODE}
done
```

For wheeled vehicles with *contact_model* = `schmid` the pressure difference between `full` and `empty` is proportional to √(W<sub>full</sub>/W<sub>empty</sub>). For tracked vehicles it is proportional to W<sub>full</sub>/W<sub>empty</sub>.

### 13. CTIS tire inflation — Stryker across soft terrain

A CTIS-equipped vehicle can deploy with reduced inflation pressure on soft ground, trading rolling resistance for a larger contact footprint and lower ground pressure. Three maps show the full trafficability envelope.

```sh
# Stryker M1126: pressure envelope from mud setting to road setting
# contact_model=inflation: P_ground ≈ p_inflation (Freitag 1965)
for MODE in low mid high; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=stryker \
    tire_pressure=${MODE} \
    contact_model=inflation \
    output=stryker_risk_${MODE} \
    output_bearing=stryker_bc
done
# low  → P = 150 kPa, A = 0.83 m²  (mud/soft ground optimised)
# mid  → P = 280 kPa, A = 0.67 m²  (standard cross-country)
# high → P = 420 kPa, A = 0.45 m²  (road — not suitable for soft soil)

# Non-CTIS vehicle: tire_pressure=low raises a fatal error
# Use tire_pressure=mid (default) or supply an explicit inflation_pressure
i.hyper.traficability \
  input=ref \
  vehicle_preset=hmmwv \
  tire_pressure=mid \
  output=hmmwv_risk \
  output_bearing=hmmwv_bc
```

### 14. Load-dependent contact model (Schmid) — JLTV weight spectrum

The Schmid (1995) model computes tire deflection from wheel load and tire stiffness: δ = F<sub>z</sub>/K<sub>t</sub>. Contact area and ground pressure both depend on weight, making the model fully responsive to *weight_mode*. Recommended when the load state is a key uncertainty.

```sh
# JLTV: load-dependent pressure across all three load states
# K_t preset value: 350,000 N/m (estimated)
for MODE in full half empty; do
  i.hyper.traficability \
    input=ref \
    vehicle_preset=jltv \
    weight_mode=${MODE} \
    contact_model=schmid \
    output=jltv_risk_schmid_${MODE} \
    output_bearing=jltv_bc_${MODE}
done
# full  (6,350 kg): δ ≈ 44 mm, P ≈ 278 kPa
# half  (5,275 kg): δ ≈ 36 mm, P ≈ 254 kPa
# empty (4,200 kg): δ ≈ 29 mm, P ≈ 226 kPa

# Override preset K_t with a measured or published value
i.hyper.traficability \
  input=ref \
  vehicle_preset=jltv \
  weight_mode=full \
  contact_model=schmid \
  tire_stiffness=420000 \
  output=jltv_risk_schmid_kt420 \
  output_bearing=jltv_bc_kt420
```

### 15. Combined: CTIS + load state + contact model

Combining all three options gives a complete pressure envelope. Example: Boxer IFV (36 t full / 28 t empty) crossing a suspected clay valley — test both worst-case load (full) on muddy terrain (CTIS low) and recovery load (empty) on standard ground:

```sh
# Boxer full load, CTIS mud setting — worst-case pressure on soft ground
i.hyper.traficability \
  input=ref \
  vehicle_preset=boxer \
  weight_mode=full \
  tire_pressure=low \
  contact_model=inflation \
  output=boxer_risk_full_mud \
  output_bearing=boxer_bc_full_mud

# Boxer empty load, CTIS standard — recovery / ferry scenario
i.hyper.traficability \
  input=ref \
  vehicle_preset=boxer \
  weight_mode=empty \
  tire_pressure=mid \
  contact_model=inflation \
  output=boxer_risk_empty_mid \
  output_bearing=boxer_bc_empty_mid

# Schmid load-dependent model — compare with inflation model
i.hyper.traficability \
  input=ref \
  vehicle_preset=boxer \
  weight_mode=full \
  contact_model=schmid \
  output=boxer_risk_schmid_full \
  output_bearing=boxer_bc_schmid_full
# full (36,000 kg): δ ≈ 63 mm/wheel, P ≈ 437 kPa  (vs. 150 kPa CTIS-low inflation)
# Note: schmid gives hard-surface estimate; inflation model is correct for soft soil
```

**Model selection guide:**

- Use `inflation` for soft deformable ground (clay, mud, sand) — the tyre equilibrates and P = p<sub>inflation</sub>. Pair with *tire_pressure=low* for CTIS vehicles to get the best-case soft-ground pressure.
- Use `geometric` when inflation data are absent (non-standard vehicles) or as a conservative hard-surface baseline.
- Use `schmid` when you need load-sensitive pressure estimates across multiple *weight_mode* states — particularly for heavier vehicles where the full/empty weight difference is large (e.g. Puma Level A 31.5 t vs. Level E 43 t).

## REFERENCES

- Bekker M.G. (1956). *Theory of Land Locomotion.* University of Michigan Press, Ann Arbor.
- Bekker M.G. (1960). *Off-the-Road Locomotion.* University of Michigan Press, Ann Arbor.
- Bekker M.G. (1969). *Introduction to Terrain-Vehicle Systems.* University of Michigan Press.
- Ben-Dor E. & Banin A. (1995). Near-infrared analysis as a rapid method to simultaneously evaluate several soil properties. *Soil Science Society of America Journal*, 59(2), 364–372.
- Chabrillat S., Goetz A.F.H., Krosley L. & Olsen H.W. (2002). Use of hyperspectral images in the identification and mapping of expansive clay soils and the role of spatial resolution. *Remote Sensing of Environment*, 82(2–3), 431–445.
- Clark R.N., King T.V.V., Klejwa M. & Swayze G.A. (1990). High spectral resolution reflectance spectroscopy of minerals. *Journal of Geophysical Research: Solid Earth*, 95(B8), 12653–12680.
- Freitag D.R. (1966). *Wheel factors and the prediction of traction and cross-country mobility.* WES Technical Report 3-726. US Army Corps of Engineers.
- Hengl T. et al. (2017). SoilGrids250m: Global gridded soil information based on machine learning. *PLOS ONE*, 12(2), e0169748.
- Hunt G.R. (1977). Spectral signatures of particulate minerals in the visible and near infrared. *Geophysics*, 42(3), 501–513.
- Karafiath L.L. & Nowatzki E.A. (1978). *Soil Mechanics for Off-Road Vehicle Engineering.* Trans Tech Publications, Clausthal. ISBN 0-87849-012-9.
- McFeeters S.K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. *International Journal of Remote Sensing*, 17(7), 1425–1432.
- Meyerhof G.G. & Hanna A.M. (1978). Ultimate bearing capacity of foundations on layered soils under inclined load. *Canadian Geotechnical Journal*, 15(4), 565–572.
- NATO STANAG 4036 (2002, 3rd ed.). *Loads and Tie-Down Provisions in Military Vehicles.* Annex B: MMP calculation and vehicle pressure classification. NATO Standardization Office.
- Nuttall C.J. (1976). *A Review of Trafficability Studies at WES 1942–1976.* DTIC ADA038065. US Army Waterways Experiment Station, Vicksburg.
- Peiret A., Sandu C., Untaroiu C. & Sandu A. (2018). Simulation techniques for off-road vehicle dynamics on soft soil. *Proc. 16th ISTVS Conference*, Budapest.
- Li H. (2013). *Computation of Vehicle–Terrain Interaction for Real-Time Off-Road Vehicle Simulation.* PhD thesis, University of Manitoba. \[eq. 2.41: load-dependent deflection δ = F<sub>z</sub>/K<sub>t</sub>\]
- Rowland D. (1972). Tracked vehicle ground pressure and its effect on soft ground performance. *Journal of Terramechanics*, 9(1), 151–194.
- Schmid I.C. (1995). Interaction of vehicle and terrain — results from 10 years research at IKK. *Journal of Terramechanics*, 32(1), 3–26.
- Saarilahti M. (2002). *Soil Interaction Model.* ECOWOOD FAIR-CT97-3081, University of Helsinki.
- Stenberg B., Viscarra Rossel R.A., Mouazen A.M. & Wetterlind J. (2010). Visible and near infrared spectroscopy in soil science. *Advances in Agronomy*, 107, 163–215.
- Terzaghi K. (1943). *Theoretical Soil Mechanics.* John Wiley & Sons, New York.
- Turnage G.W. & Freitag D.R. (1979). *Methodology for predicting vehicle cross-country performance.* WES Miscellaneous Paper GL-79-17. DTIC ADA087226. US Army Corps of Engineers.
- US Department of the Army (1990). *FM 5-33: Terrain Analysis.* Headquarters, Department of the Army, Washington DC.
- Wong J.Y. (2010). *Terramechanics and Off-Road Vehicle Engineering*, 2nd ed. Elsevier, Oxford.

## SEE ALSO

[i.hyper.geology](i.hyper.geology.html), [i.hyper.indices](i.hyper.indices.html), [i.hyper.albedo](i.hyper.albedo.html)

## AUTHORS

GRASS Development Team

