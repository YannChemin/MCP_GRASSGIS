# The 149-class topographic entity scheme

A neutral vocabulary (from the map-styles report's `scheme/classes.yaml`) large enough to hold
every surveyed standard and small enough to compare them. Use it as the `cls` column of your
vector maps: the generated rules and render scripts style on it, and a legend then follows the
standard's themed block order instead of an arbitrary one.

Per-class inks, widths (pt), dash, casings and glyphs per palette: `assets/registry/class_matrix.csv`
and `assets/colors/<palette>_class.csv`.

Total classes: 149.

| cls | geom | group | name | named by | substituted in |
|---|---|---|---|---|---|
| **road.motorway** | line | transport_road | Motorway | 10 palettes | eu_clc(FALL) |
| **road.dual** | line | transport_road | Trunk road, dual carriageway | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **road.main** | line | transport_road | Main road | 10 palettes | eu_clc(FALL) |
| **road.regional** | line | transport_road | Regional road | 10 palettes | eu_clc(FALL) |
| **road.local** | line | transport_road | Local road | 10 palettes | eu_clc(FALL) |
| **road.other** | line | transport_road | Unclassified road | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **road.track** | line | transport_road | Track, driveable path | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **road.path** | line | transport_road | Path, footpath | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **road.cycle** | line | transport_road | Cycle track, greenway | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **road.stairs** | line | transport_road | Stairway | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.bridge** | point | transport_road | Bridge | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.tunnel** | label | transport_road | Tunnel | 3 palettes | ppr_hazard(GROUP) |
| **structure.ford** | point | transport_road | Ford | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.lock** | point | transport_road | Lock | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.toll** | point | transport_road | Toll booth | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.barrier** | point | transport_road | Barrier | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.levelcross** | point | transport_road | Level crossing | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **line.fence** | line | transport_road | Fence | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **line.wall** | line | transport_road | Wall | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **line.hedge** | line | transport_road | Hedge | 4 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **line.layon** | line | transport_road | Ridge and furrow, forest ride | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **rail.double** | line | transport_rail | Railway, one or two tracks | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **rail.narrow** | line | transport_rail | Narrow-gauge railway | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **rail.disused** | line | transport_rail | Disused railway | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **cable.car** | line | transport_rail | Aerial cableway, ski lift | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **route.ferry** | line | transport_rail | Ferry route | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.pier** | point | transport_rail | Pier, jetty | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.aerodrome** | point | transport_rail | Aerodrome | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **admin.area.airport** | area | transport_rail | Airfield area | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **stream.river** | line | hydrography | Perennial stream | 10 palettes | eu_clc(FALL) |
| **stream.canal** | line | hydrography | Canal, aqueduct | 10 palettes | eu_clc(FALL) |
| **hydro.area** | area | hydrography | Water body | 11 palettes | - |
| **cover.marsh** | area | hydrography | Marsh, wetland | 11 palettes | - |
| **cover.tidal** | area | hydrography | Intertidal flat | 10 palettes | eu_clc(FALL) |
| **relief.spot** | point | hydrography | Spot height | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **line.power** | line | energy | Power transmission line | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **line.pipeline** | line | energy | Pipeline | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.pylone** | point | energy | Transmission pylon | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.weir** | point | energy | Dam, weir, dyke | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **boundary.state** | line | boundaries | International boundary | 10 palettes | eu_clc(FALL) |
| **boundary.department** | line | boundaries | Department boundary | 10 palettes | eu_clc(FALL) |
| **boundary.region** | line | boundaries | Region boundary | 10 palettes | eu_clc(FALL) |
| **boundary.arrondissement** | line | boundaries | District boundary | 10 palettes | eu_clc(FALL) |
| **boundary.canton** | line | boundaries | Cantonal boundary | 10 palettes | eu_clc(FALL) |
| **boundary.commune** | line | boundaries | Municipal boundary | 10 palettes | eu_clc(FALL) |
| **parcellaire.parcel** | line | boundaries | Cadastral parcel | 9 palettes | atkis_sk25(FALL), eu_clc(FALL) |
| **parcellaire.section** | line | boundaries | Cadastral section | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **area.forest** | line | boundaries | State forest boundary | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **area.park** | line | boundaries | Natural park boundary | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **area.reserve** | line | boundaries | Nature reserve boundary | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **area.regulated** | line | boundaries | Regulated area | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **area.military** | area | boundaries | Military area | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **area.firing** | area | boundaries | Firing ground | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **place.city** | area | settlement | City, urban fabric | 11 palettes | - |
| **place.town** | area | settlement | Town fabric | 10 palettes | ppr_hazard(GROUP) |
| **place.village** | area | settlement | Village | 10 palettes | ppr_hazard(GROUP) |
| **place.hamlet** | area | settlement | Hamlet | 10 palettes | ppr_hazard(GROUP) |
| **admin.area.industrial** | area | settlement | Industrial area | 10 palettes | ppr_hazard(GROUP) |
| **admin.area.commercial** | area | settlement | Commercial area | 10 palettes | ppr_hazard(GROUP) |
| **admin.area.residential** | area | settlement | Residential area, campus | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **admin.area.sports** | area | settlement | Sports ground | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **admin.area.cemetery** | area | settlement | Cemetery | 10 palettes | eu_clc(FALL) |
| **admin.area.park** | area | settlement | Park, public garden | 10 palettes | ppr_hazard(GROUP) |
| **structure.building** | area | settlement | Building | 10 palettes | eu_clc(FALL) |
| **structure.greenhouse** | area | settlement | Greenhouse | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.dam** | point | settlement | Dam across a watercourse | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.embankment** | line | relief | Embankment, cut | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.cut** | line | relief | Cutting | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.retaining** | line | relief | Retaining wall | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **structure.ruins** | area | settlement | Ruined structure | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **cover.wood.broadleaf** | area | vegetation | Broad-leaved forest | 10 palettes | ppr_hazard(GROUP) |
| **cover.wood.conifer** | area | vegetation | Coniferous forest | 10 palettes | ppr_hazard(GROUP) |
| **cover.wood.mixed** | area | vegetation | Mixed forest | 10 palettes | ppr_hazard(GROUP) |
| **cover.wood.open** | area | vegetation | Open woodland | 10 palettes | ppr_hazard(GROUP) |
| **cover.heath** | area | vegetation | Heath, moorland | 10 palettes | ppr_hazard(GROUP) |
| **cover.vine** | area | vegetation | Vineyard | 10 palettes | ppr_hazard(GROUP) |
| **cover.orchard** | area | vegetation | Orchard, hop garden, rice field | 10 palettes | ppr_hazard(GROUP) |
| **cover.grass** | area | vegetation | Grassland, meadow | 10 palettes | ppr_hazard(GROUP) |
| **cover.crop** | area | vegetation | Arable land | 10 palettes | ppr_hazard(GROUP) |
| **cover.sand** | area | vegetation | Sand, dune | 10 palettes | ppr_hazard(GROUP) |
| **cover.scree** | area | vegetation | Scree, talus | 10 palettes | ppr_hazard(GROUP) |
| **cover.rock** | area | vegetation | Rock outcrop | 10 palettes | ppr_hazard(GROUP) |
| **cover.glacier** | area | vegetation | Glacier, snowfield | 10 palettes | ppr_hazard(GROUP) |
| **cover.wet** | area | vegetation | Wet meadow | 11 palettes | - |
| **cover.tree.remarkable** | point | vegetation | Individual tree | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.contour** | line | relief | Index contour | 10 palettes | eu_clc(FALL) |
| **relief.contour.normal** | line | relief | Intermediate contour | 10 palettes | eu_clc(FALL) |
| **relief.contour.intermediate** | line | relief | Supplementary contour | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.contour.depression** | line | relief | Depression contour | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.crag** | line | relief | Cliff, crag | 4 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **relief.cliff** | line | relief | Sea cliff | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.block** | point | relief | Boulder | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.hole** | point | relief | Sinkhole, excavation | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.sandpit** | area | relief | Sand and gravel pit | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **relief.crevasse** | line | relief | Crevasse | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.mark.geodetic** | point | relief | Geodetic mark | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.church** | point | services | Church | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.chapel** | point | services | Chapel | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.moslem** | point | services | Mosque | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.jewish** | point | services | Synagogue | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.cemetery** | point | services | Cemetery sign | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.townhall** | point | services | Town hall | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.school** | point | services | School | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.hospital** | point | services | Hospital | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.pharmacy** | point | services | Pharmacy | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.doctor** | point | services | Doctor | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.police** | point | services | Police | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.post** | point | services | Post office | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.fuel** | point | services | Fuel station | 4 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.parking** | point | services | Car park | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.station** | point | services | Railway station | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.cablecar** | point | services | Aerial lift station | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.industry** | point | services | Industry | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.silo** | point | services | Silo | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.mast** | point | services | Mast, transmitter | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.windturbine** | point | services | Wind turbine | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.windmill** | point | services | Windmill | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.tower** | point | services | Tower | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.fort** | point | services | Fort, castle | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.blockhouse** | point | services | Bunker | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.ruins** | point | services | Ruin sign | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.archaeologic** | point | services | Archaeological site | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.menhir** | point | services | Menhir, dolmen | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.information** | point | services | Tourist information | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.viewpoint** | point | services | Viewpoint | 4 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.picnic** | point | services | Picnic site | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.camping** | point | services | Campsite | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.hostel** | point | services | Hostel, mountain hut | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.hut** | point | services | Shelter hut | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.shelter** | point | services | Open shelter | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.sports** | point | services | Sports ground | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.pool** | point | services | Swimming pool | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.golf** | point | services | Golf course | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.hiking** | point | services | Marked hiking route | 3 palettes | atkis_sk25(FALL), eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP) |
| **pub.climbing** | point | services | Climbing, via ferrata | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.port** | point | services | Port, harbour | 5 palettes | atkis_sk25(FALL), ca_nts50(GROUP), eu_clc(FALL), fr_ign25(GROUP), ppr_hazard(GROUP), us_usgs_tm(GROUP) |
| **pub.layby** | point | services | Lay-by, rest area | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.radioalt** | point | services | Radio altitude marker | 0 palettes | atkis_sk25(FALL), ca_nts50(GROUP), eu_clc(FALL), fr_ign25(GROUP), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP), us_usgs_tm(GROUP) |
| **pub.lighthouse** | point | marks | Lighthouse | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.beacon** | point | marks | Beacon, landmark | 9 palettes | eu_clc(FALL), ppr_hazard(GROUP) |
| **pub.light** | point | marks | Light | 8 palettes | atkis_sk25(FALL), eu_clc(FALL), ppr_hazard(GROUP) |
| **hazard.flood** | area | risk | Flood hazard | 5 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL) |
| **ppr.zone** | area | risk | Risk-plan zoning | 5 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL) |
| **hazard.clay** | area | risk | Clay shrink-swell hazard | 5 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL) |
| **hazard.slide** | area | risk | Mass movement | 5 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL) |
| **hazard.erosion** | line | risk | Bank erosion | 5 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL) |
| **hazard.submersion** | area | risk | Marine submersion | 5 palettes | eu_clc(FALL), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL) |
| **clc** | area | vegetation | Corine Land Cover class | 0 palettes | atkis_sk25(FALL), ca_nts50(GROUP), eu_clc(FALL), fr_ign25(GROUP), ign_attenue(FALL), ign_classique(FALL), ign_gris(FALL), ign_planign(FALL), ign_transparent(FALL), ppr_hazard(GROUP), us_usgs_tm(GROUP) |
| **label** | label | toponymy | Toponym | 0 palettes | ca_nts50(GROUP), fr_ign25(GROUP), ppr_hazard(GROUP), us_usgs_tm(GROUP) |

## Quantitative rules that are part of the sign

- **road.motorway** - defined by function (limited access, double carriageway); drawn with a double casing at 1:25 000
- **road.track** - carrossable = passable by an ordinary vehicle; viabilité classes good/medium/narrow/irregularly maintained
- **road.cycle** - added emphasis in the 2026 SCAN 25 legend revision
- **line.wall** - a wall is only shown when it is more than 2 m high (FR-IGN-0001)
- **rail.double** - the number of parallel strokes encodes the number of tracks (1 to 4+)
- **stream.river** - a watercourse wider than 7.50 m at its mouth must be drawn as a double line (FR-IGN-0001); intermittent courses are dashed
- **hydro.area** - all standing water is one blue; temporary water is the same blue at reduced opacity (FR-IGN-0004)
- **cover.tidal** - the 0 m datum line separates wetted from drying area; drying heights are printed in metres and decimetres
- **line.power** - pylons are shown at intervals; the voltage is printed alongside when known
- **boundary.state** - a disputed line is dashed and its colour attuned (FR-IGN-0004 LIM_ETAT_CONTESTE)
- **boundary.commune** - shown only where the commune limit is not also the limit of a built-up area
- **parcellaire.parcel** - the cadastre is its own colour family: parcel lines violet, section lines green (FR-IGN-0004)
- **place.city** - the built-up area is a tint; individual buildings above 40 m² at 1:25 000 are added in ink
- **place.village** - named from 200 inhabitants at 1:25 000; below that a hamlet, in smaller type
- **place.hamlet** - 100 000 to under 200 inhabitants get a name; isolated dwellings do not
- **structure.building** - filled in ink when the smallest side exceeds 0.5 mm on the sheet, outline only below (FR-IGN-0001)
- **relief.embankment** - hachures point downslope; the sign is given at the top of the slope
- **cover.wood.broadleaf** - a wood is a tint plus, where deciduous, an annual-tree symbol every ~1 cm²; the species is named when uniform
- **cover.vine** - vines are shown as a regular hatched pattern; the sign is used from 0.25 mm² on the sheet
- **cover.tree.remarkable** - an isolated tree is shown when it is a landmark (FR-IGN-0001)
- **relief.contour** - at 1:25 000 the interval is 5 m, the index contour every 20 m, with intermediate 2.5 m and supplementary 1 m ranks; ground, glacier and rock contours are three separate inks
- **pub.mark.geodetic** - a triangle with a dot; the height is printed only for a triangulation station
- **pub.church** - a cross is added to the building only when the tower carries a steeple (FR-IGN-0001)
- **pub.hiking** - the 2026 revision lifts waymarked routes (GR, PR, GR de pays) to their own colour family
- **pub.port** - BD TOPO nomme une classe « Port » (§13.3 Équipement de transport) dont l'attribut « Nature détaillée » la divise en Port de commerce, de pêche, de plaisance, halte fluviale, rade, darse, port militaire, port national : un seul signe, huit natures juridiques
- **pub.lighthouse** - a lighthouse is a landmark and is always shown; its colour and character of light are given on charts, not on topographic maps
- **hazard.flood** - three hazard levels, blue tints deepening with the hazard; the standard fixes the classes, not the RGB
- **ppr.zone** - R prohibitive, B prescribed, V restrained urbanisation; the code prescribes the document, not the colours
- **hazard.clay** - national map at 1:125 000: orange = medium, yellow = weak, white = presumed unexposed
- **clc** - a closed code list; the colour is bound to the 5-digit code, not to the class name
- **label** - the typeface family, size and case carry the class: a city of more than 100 000 inhabitants is set in large capitals, a hamlet under 200 in small roman; water is blue italic, woods are green roman, relief is brown
