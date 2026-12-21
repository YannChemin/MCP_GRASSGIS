# i.hyper.beetroot

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.beetroot`
> **Language**: make, python. Entry point: `i.hyper.beetroot.py`.
> **Status**: local source; not necessarily published online.

Sugar beet soilborne disease characterisation (ICQP) from a hyperspectral 3D raster: identification, disease type classification, severity quantification and progression prediction

## Interface (from parser directives / C definitions)

Flags:

- `-d` Use the first derivative of the spectra instead of reflectance, to sharpen subtle differences and remove baseline effects
- `-m` Build a plant mask by thresholding NDVI at ndvi_threshold=
- `-n` Only use bands marked valid in the band metadata
- `-t` Also run the two-band combination analysis, scoring every pair of selected bands with a random forest; written to report=
- `-i` Info mode: print the band coverage and the reference spectral regions, then exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster(s) with reflectance, from i.hyper.import or i.hyper.atcorr; several maps, in acquisition order, only for task=prediction |
| task | string | no |  | identification | ICQP objective — identification: healthy vs infected / classification: F. oxysporum vs R. solani on infected plants / quantification: per-pixel severity class and infected-pixel percentage / prediction: temporal near-infrared decline over a dated series |
| pathogen | string | no |  | fusarium | Pathogen whose disease rating scale applies to rating_column — fusarium: 0-4 (0 healthy, 1-4 infected) / rhizoctonia: 0-7 (0-3 healthy, 4-7 infected) |
| output |  | no |  |  | Output class map (identification, classification, quantification) or near-infrared slope map (prediction) |
| probability |  | no |  |  | Output map of the predicted class probability, 0-1 (not written for prediction) |
| output_prefix | string | no |  |  | Prefix for the additional maps: per-class probability maps, and for task=prediction the per-date near-infrared maps and the infection onset map |
| training |  | no |  |  | Points contribute the spectrum of their own pixel; areas contribute means= mean spectra each averaged over a random fraction= of their plant pixels |
| rating_column |  | no |  |  | Attribute column with the numeric visual disease rating (0-4 for fusarium, 0-7 for rhizoctonia); mapped to the task's classes through pathogen= |
| class_column |  | no |  |  | Attribute column with an explicit class label, used instead of rating_column; for task=classification it holds the pathogen name |
| model |  | no |  |  | Trained model file to apply; written instead of read when save_model= is given |
| save_model |  | no |  |  | File to write the trained model to, for reuse on other scenes |
| classifier | string | no |  | knn | Classifier — knn: k-nearest neighbours, k=5, Euclidean, standardised (best across all ICQP tasks in Abdalla et al. 2025) / rf: random forest / svm: support vector machine, RBF / mlp: multilayer perceptron / logreg: multinomial logistic regression, L2, lbfgs |
| features | string | no |  | anova | Input feature set — full: every band / anova: the nbands= most discriminant bands by one-way ANOVA F (the study's best input) / vis: the six vegetation indices combined / ari1,cired,ndvi,pri,sr,vre1: a single vegetation index |
| nbands | integer | no |  | 40 | Number of bands kept by the ANOVA selection (features=anova); the study used 40, and 120 to widen the selection into the visible range |
| pca | integer | no |  | 0 | Project the features onto this many principal components before classification; 0 disables PCA, the study used 3 |
| folds | integer | no |  | 5 | Number of stratified cross-validation folds used to report accuracy, precision, recall, F1 and IoU; 0 disables cross-validation |
| neighbors | integer | no |  | 5 | Number of neighbours k for classifier=knn |
| trees | integer | no |  | 200 | Number of trees for classifier=rf |
| mask |  | no |  |  | Plant mask raster; non-null, non-zero pixels are plant. Replaces the NDVI mask of the -m flag |
| ndvi_threshold | double | no |  | 0.3 | NDVI above which a pixel counts as plant when the -m flag builds the mask |
| means | integer | no |  | 100 | Number of mean spectra drawn per training area, each averaged over a random subset of that area's plant pixels (areas only; the study drew 100) |
| fraction | double | no |  | 0.5 | Fraction of an area's plant pixels averaged into each mean spectrum |
| dates | double | no | yes |  | Days post inoculation of each input map, in the same order (task=prediction) |
| zones | string | no |  |  | Vector of plant areas over which the infected-pixel percentage is reported (task=quantification); defaults to training= |
| report |  | no |  |  | File to write the selected bands and the cross-validation metrics to, as JSON |
| min_wavelength | double | no |  |  | Lowest wavelength to use (nm); defaults to the sensor's own range |
| max_wavelength | double | no |  |  | Highest wavelength to use (nm); defaults to the sensor's own range |
| seed | integer | no |  | 1 | Random seed for the spectral-mean augmentation and the classifiers |

## Source map

- `i.hyper.beetroot.py`: `_cleanup@439`, `_tmp@453`, `_load_g3d_lib@467`, `extract_band@498`, `_convert_wl_nm@525`, `_load_hyper_json_bands@547`, `_parse_wl_from_r3info@589`, `get_band_info@607`, `load_cube@717`, `write_raster@737`, `write_class_raster@746`, `band_at@774`, `build_plant_mask@779`, `first_derivative@826`, `vegetation_indices@837`, `anova_f_scores@880`, `select_anova_bands@925`, `region_coverage@935`, `_vector_is_area@948`, `read_training_labels@957`, `rasterize_training@992`, `collect_training_samples@1007`, `map_ratings_to_classes@1077`, `map_text_to_classes@1132`, `build_classifier@1148`, `iou_per_class@1196`, `cross_validate@1216`, `two_band_analysis@1355`, `build_features@1407`, `apply_pca@1442`, `save_model_file@1469`, `load_model_file@1478`, `classify_scene@1497`, `infected_percentage@1567`, `zonal_infected_percentage@1583`, `nir_mean_map@1605`, `temporal_slope@1621`, `report_selection@1648`, `print_metrics@1681`, `write_report@1710`
- `tests/conftest.py`: `_grass_python_path@22`, `beetroot@43`, `sklearn@59`
- `tests/i_hyper_beetroot_test.py`: `leaf_spectrum@20`, `rng@47`, `test_band_at_picks_the_nearest_band@56`, `test_ndvi_is_high_for_a_healthy_leaf@63`, `test_ndvi_falls_as_the_canopy_collapses@69`, `test_all_six_indices_are_computed@78`, `test_an_unknown_index_is_rejected@85`, `test_first_derivative_keeps_the_shape@96`, `test_first_derivative_peaks_on_the_red_edge@101`, `test_first_derivative_removes_a_baseline_offset@108`, `test_anova_scores_are_finite_and_non_negative@119`, `test_anova_needs_two_classes@134`, `test_anova_selection_returns_sorted_unique_bands@140`, `test_anova_selection_is_capped_at_the_band_count@153`, `test_identification_selection_favours_the_chlorophyll_region@164`, `test_classification_selection_favours_the_near_infrared@193`, `test_region_coverage_bounds@228`, `test_fusarium_identification_splits_at_rating_zero@239`, `test_rhizoctonia_identification_splits_at_rating_three@248`, `test_quantification_keeps_every_severity_class@256`, `test_a_rating_outside_the_scale_is_rejected@266`, `test_a_non_numeric_rating_is_rejected@271`, `test_text_labels_become_consecutive_codes@276`, `test_feature_sets_have_the_expected_width@290`, `test_vegetation_indices_ignore_the_derivative_flag@319`, `test_anova_features_do_follow_the_derivative_flag@329`, `test_anova_features_need_a_band_selection@341`, `test_iou_is_one_for_a_perfect_prediction@352`, `test_iou_matches_its_definition@358`, `test_iou_of_an_absent_class_is_not_a_number@367`, `test_infected_percentage_counts_only_plant_pixels@378`, `test_infected_percentage_without_plant_pixels_is_not_a_number@384`, `test_zonal_percentages_are_reported_per_plant@389`, `test_nir_mean_uses_only_the_requested_region@404`, `test_nir_mean_fails_when_the_region_is_absent@412`, `test_a_declining_canopy_gives_a_negative_slope@419`, `test_a_stable_canopy_gives_a_flat_slope@426`, `test_a_missing_date_leaves_a_null_slope@432`, `test_identical_dates_are_rejected@441`, `test_every_classifier_separates_healthy_from_infected@454`

## Documentation found in the project

<!-- source: i.hyper.beetroot.html -->

## DESCRIPTION

*i.hyper.beetroot* characterises soilborne disease in sugar beet (*Beta vulgaris*) from a hyperspectral 3D raster, following the all-in-one ICQP framework of Abdalla et al. (2025). The two pathogens the framework was built on are *Fusarium oxysporum* f. sp. *betae*, which causes Fusarium yellows, and *Rhizoctonia solani*, which causes Rhizoctonia root and crown rot.

ICQP stands for the four questions disease management asks: is a disease present (**I**dentification), which disease is it (**C**lassification), how bad is it (**Q**uantification) and how will it progress (**P**rediction). The module answers each of them through **task=**, over one shared pipeline:

| **task**           | Question               | Classes                             | Region reported as optimal                        |
|--------------------|------------------------|-------------------------------------|---------------------------------------------------|
| **identification** | Is the plant infected? | healthy, infected                   | 670-700 nm, chlorophyll and carotenoid absorption |
| **classification** | Which pathogen?        | *F. oxysporum*, *R. solani*         | 830-1000 nm, near-infrared                        |
| **quantification** | How severe?            | the rating scale’s severity classes | 540-800 nm, red edge                              |
| **prediction**     | How is it progressing? | — (near-infrared slope)             | 830-1000 nm, near-infrared                        |

No single spectral region and no single classifier is best at all four tasks, which is the central finding of the source study. The module therefore selects the bands for each task from the training data itself, and reports how much of that selection falls inside the region the study found optimal for that task, so a run can be compared against the published result.

### Pipeline

1.  **Plant masking.** Reflectance is only meaningful over the plant, so the background is excluded first. The source study segmented the plant with a DeepLabv3+ network; here the mask comes either from **mask=**, any raster whose non-null, non-zero pixels are plant (so a segmentation produced elsewhere can be used directly), or from the **-m** flag, which thresholds NDVI at **ndvi_threshold=**.
2.  **Training spectra.** **training=** is a vector of labelled plants. Point features contribute the spectrum of their own pixel. Area features contribute **means=** mean spectra, each averaged over a random **fraction=** of that area’s plant pixels — the augmentation that turns one imaged plant into 100 observations in the source study.
3.  **First derivative.** With **-d** the spectra are differentiated with respect to wavelength before anything else, which sharpens subtle differences and removes baseline offsets.
4.  **Feature selection.** With **features=anova** a one-way ANOVA F statistic is computed per band against the class labels and the **nbands=** highest scoring bands are kept. The study used 40 bands, and 120 to widen the selection into the visible range.
5.  **Dimensionality reduction.** **pca=** projects the features onto that many principal components; the study used three. **pca=0**, the default, keeps the features as they are.
6.  **Classification.** One of five classifiers is fitted and cross-validated.
7.  **Application.** Every plant pixel of the cube is classified, and the class map, the probability of the predicted class and the per-class probability maps are written.

### Classifiers

**classifier=** selects **knn** (the default), **rf**, **svm**, **mlp** or **logreg**. Hyperparameters follow the source study: KNN uses k = 5 Euclidean neighbours on standardised features, SVM an RBF kernel, LogReg a multinomial model with L2 regularisation solved by L-BFGS. KNN was the strongest classifier at every ICQP task in that study — about 99-100 % accuracy at identification, 99 % at disease type classification and 97 % accuracy with 94 % IoU at severity quantification — so it is the default here. Random forest, by contrast, was reliable at identification but weak at quantification (56 % accuracy, 30 % IoU), so a disagreement between the two is worth examining rather than averaging.

### Feature sets

**features=** selects the input the classifier sees:

- **full** — every band of the cube;
- **anova** — the **nbands=** most discriminant bands (the default, and the best input in the source study);
- **vis** — the six vegetation indices below, combined;
- **ari1**, **cired**, **ndvi**, **pri**, **sr**, **vre1** — a single index.

| Index     | Formula                       |
|-----------|-------------------------------|
| **ari1**  | 1/R550 - 1/R700               |
| **cired** | R800/R720 - 1                 |
| **ndvi**  | (R800 - R670) / (R800 + R670) |
| **pri**   | (R531 - R570) / (R531 + R570) |
| **sr**    | R800 / R670                   |
| **vre1**  | R740 / R720                   |

The indices are the baseline against which the ANOVA selection is judged. They are always computed on reflectance, never on the derivative, because their formulas are defined on reflectance.

### Labels

Training labels come from one attribute column, either as a visual disease rating (**rating_column=**) or as an explicit class name (**class_column=**).

A rating is interpreted through **pathogen=**, because the two scales differ:

| **pathogen**    | Scale | Healthy | Ratings                                                                                                                            |
|-----------------|-------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| **fusarium**    | 0-4   | 0       | 0 healthy, 1 stunted, 2 chlorotic, 3 withering, 4 dead                                                                             |
| **rhizoctonia** | 0-7   | 0-3     | 0 healthy, 1 minimally superficial, 2 moderately superficial, 3 advanced superficial, 4 moderate, 5 advanced, 6 severe, 7 terminal |

For **task=identification** the rating is split at that pathogen’s healthy threshold. For **task=quantification** every rating becomes its own severity class. **task=classification** separates the two pathogens, which no rating can express, so it requires **class_column=**; healthy plants are dropped from the training set, as in the source study. The model it fits therefore knows only the two pathogens, and will label a healthy plant as one of them. Run **task=identification** first and pass its infected pixels as **mask=**, so that the pathogen map covers only the plants the first step found infected.

### Quantification

**task=quantification** writes a per-pixel severity class map and reports the infected-pixel percentage — the share of a plant’s own pixels that are not healthy, which is how the source study expresses severity. With **zones=** (or, by default, the training vector) the percentage is also reported per plant. Cross-validation reports IoU per class alongside accuracy, the pair of metrics the study uses for this task.

### Prediction

**task=prediction** takes several cubes of the same scene in **input=**, in acquisition order, with their days post inoculation in **dates=**. For each date the mean reflectance over 830-1000 nm is computed per plant pixel, and an ordinary least-squares slope is fitted through the series. **output=** is that slope, in reflectance per day: a negative slope is the gradual near-infrared decline that the source study found to track infection, while healthy plants stay flat.

With **model=** as well, the model is applied at every date and **output_prefix=**\_onset records the earliest date at which each pixel was classified as infected. **output_prefix=** also writes the per-date mean near-infrared maps.

This is a trend measurement, not a forecast. The source study is explicit that forecasting disease development would need a temporal model such as an LSTM and a higher observation frequency than the data supported.

### Models

**save_model=** writes the fitted classifier together with everything needed to reapply it: the band selection, the PCA, the class names and the sensor’s wavelength grid. **model=** reads it back and applies it to another scene, which is refused if that scene’s wavelength grid differs.

## NOTES

The module expects **reflectance**, not digital numbers. Convert first with *i.hyper.import* and, for airborne or satellite data, *i.hyper.atcorr*.

The computational region must match the cube; set it with `g.region raster_3d=<cube>` before running. The whole cube is held in memory, so a large scene needs the region narrowed to the area of interest.

Cross-validation needs several labelled plants per class. Folds are split by plant, not by spectrum, whenever a training area contributed more than one mean spectrum. The augmented spectra of one plant are not independent observations, and splitting them across folds would put near-duplicates on both sides of the split and inflate every metric. The accuracies reported here are therefore conservative compared with a naive per-spectrum split.

That split is only approximate when plants are few. A fold whose training set ends up missing a class is skipped, and if no fold survives the module reports no metrics rather than the near-zero accuracy such a fold would produce. Two plants per class is not enough; aim for at least **folds=** plants per class.

The source study worked on greenhouse close-range imagery of potted plants with a Specim IQ (400-1000 nm, 204 bands, 7 nm resolution). Its optimal regions and its accuracies are properties of that setting. Applying the module to field or airborne data is reasonable, but the band selection should be re-run on training data from that setting rather than assumed.

**scikit-learn** is required, and **joblib** for **model=** and **save_model=**. Both are imported only after the parser has run.

## EXAMPLES

Inspect the cube’s coverage of the reference regions:

<div id="cb1" class="sourceCode">

``` sourceCode
g.region raster_3d=beet_cube -p3
i.hyper.beetroot input=beet_cube -i
```

</div>

Identify infected plants, training on rated plant polygons:

<div id="cb2" class="sourceCode">

``` sourceCode
i.hyper.beetroot input=beet_cube task=identification \
    training=plants rating_column=rating pathogen=fusarium \
    output=beet_infected probability=beet_infected_p \
    features=anova nbands=40 classifier=knn -m -d \
    report=identification.json
```

</div>

Classify the pathogen, restricted to the pixels the first step found infected:

<div id="cb3" class="sourceCode">

``` sourceCode
i.hyper.beetroot input=beet_cube task=classification \
    training=plants class_column=pathogen \
    output=beet_pathogen classifier=knn nbands=40 \
    mask=beet_infected
```

</div>

Quantify severity and report the infected-pixel percentage per plant:

<div id="cb4" class="sourceCode">

``` sourceCode
i.hyper.beetroot input=beet_cube task=quantification \
    training=plants rating_column=rating pathogen=fusarium \
    output=beet_severity zones=plants \
    classifier=knn nbands=40 pca=3 -m \
    report=severity.json
```

</div>

Train once and apply the model to a later scene:

<div id="cb5" class="sourceCode">

``` sourceCode
i.hyper.beetroot input=beet_cube_d07 task=identification \
    training=plants rating_column=rating save_model=beet_knn.model -m

i.hyper.beetroot input=beet_cube_d20 task=identification \
    model=beet_knn.model output=beet_infected_d20 -m
```

</div>

Track the near-infrared decline over a time series:

<div id="cb6" class="sourceCode">

``` sourceCode
i.hyper.beetroot task=prediction \
    input=beet_d07,beet_d10,beet_d13,beet_d16,beet_d20 \
    dates=7,10,13,16,20 \
    model=beet_knn.model \
    output=beet_nir_slope output_prefix=beet_series -m
```

</div>

## REFERENCES

Abdalla, A., Todd, O.E., Pennam, S.V.P.K., Hoopes, E., Nguyen, N.T., Dorn, K.M., Dao, P.D. (2025). All-in-one machine learning framework for early detection and characterization of sugar beet diseases using hyperspectral imaging. *Smart Agricultural Technology* 12:101633. [doi:10.1016/j.atech.2025.101633](https://doi.org/10.1016/j.atech.2025.101633) (CC BY 4.0)

## SEE ALSO

*[i.hyper.atcorr](i.hyper.atcorr.html), [i.hyper.cropname](i.hyper.cropname.html), [i.hyper.import](i.hyper.import.html), [i.hyper.indices](i.hyper.indices.html), [i.hyper.specresamp](i.hyper.specresamp.html), [i.hyper.spectroscopy](i.hyper.spectroscopy.html), [r3.what](r3.what.html), [v.to.rast](v.to.rast.html)*

## AUTHORS

Yann Chemin

<!-- source: i.hyper.beetroot.md -->

## DESCRIPTION

*i.hyper.beetroot* characterises soilborne disease in sugar beet (*Beta
vulgaris*) from a hyperspectral 3D raster, following the all-in-one ICQP
framework of Abdalla et al. (2025). The two pathogens the framework was built
on are *Fusarium oxysporum* f. sp. *betae*, which causes Fusarium yellows, and
*Rhizoctonia solani*, which causes Rhizoctonia root and crown rot.

ICQP stands for the four questions disease management asks: is a disease
present (**I**dentification), which disease is it (**C**lassification), how bad
is it (**Q**uantification) and how will it progress (**P**rediction). The
module answers each of them through **task=**, over one shared pipeline:

| **task** | Question | Classes | Region reported as optimal |
|---|---|---|---|
| **identification** | Is the plant infected? | healthy, infected | 670-700 nm, chlorophyll and carotenoid absorption |
| **classification** | Which pathogen? | *F. oxysporum*, *R. solani* | 830-1000 nm, near-infrared |
| **quantification** | How severe? | the rating scale's severity classes | 540-800 nm, red edge |
| **prediction** | How is it progressing? | — (near-infrared slope) | 830-1000 nm, near-infrared |

No single spectral region and no single classifier is best at all four tasks,
which is the central finding of the source study. The module therefore selects
the bands for each task from the training data itself, and reports how much of
that selection falls inside the region the study found optimal for that task,
so a run can be compared against the published result.

### Pipeline

1. **Plant masking.** Reflectance is only meaningful over the plant, so the
   background is excluded first. The source study segmented the plant with a
   DeepLabv3+ network; here the mask comes either from **mask=**, any raster
   whose non-null, non-zero pixels are plant (so a segmentation produced
   elsewhere can be used directly), or from the **-m** flag, which thresholds
   NDVI at **ndvi_threshold=**.
2. **Training spectra.** **training=** is a vector of labelled plants. Point
   features contribute the spectrum of their own pixel. Area features
   contribute **means=** mean spectra, each averaged over a random
   **fraction=** of that area's plant pixels — the augmentation that turns one
   imaged plant into 100 observations in the source study.
3. **First derivative.** With **-d** the spectra are differentiated with
   respect to wavelength before anything else, which sharpens subtle
   differences and removes baseline offsets.
4. **Feature selection.** With **features=anova** a one-way ANOVA F statistic
   is computed per band against the class labels and the **nbands=** highest
   scoring bands are kept. The study used 40 bands, and 120 to widen the
   selection into the visible range.
5. **Dimensionality reduction.** **pca=** projects the features onto that many
   principal components; the study used three. **pca=0**, the default, keeps
   the features as they are.
6. **Classification.** One of five classifiers is fitted and cross-validated.
7. **Application.** Every plant pixel of the cube is classified, and the class
   map, the probability of the predicted class and the per-class probability
   maps are written.

### Classifiers

**classifier=** selects **knn** (the default), **rf**, **svm**, **mlp** or
**logreg**. Hyperparameters follow the source study: KNN uses k = 5 Euclidean
neighbours on standardised features, SVM an RBF kernel, LogReg a multinomial
model with L2 regularisation solved by L-BFGS. KNN was the strongest classifier
at every ICQP task in that study — about 99-100 % accuracy at identification,
99 % at disease type classification and 97 % accuracy with 94 % IoU at severity
quantification — so it is the default here. Random forest, by contrast, was
reliable at identification but weak at quantification (56 % accuracy, 30 %
IoU), so a disagreement between the two is worth examining rather than
averaging.

### Feature sets

**features=** selects the input the classifier sees:

- **full** — every band of the cube;
- **anova** — the **nbands=** most discriminant bands (the default, and the
  best input in the source study);
- **vis** — the six vegetation indices below, combined;
- **ari1**, **cired**, **ndvi**, **pri**, **sr**, **vre1** — a single index.

| Index | Formula |
|---|---|
| **ari1** | 1/R550 - 1/R700 |
| **cired** | R800/R720 - 1 |
| **ndvi** | (R800 - R670) / (R800 + R670) |
| **pri** | (R531 - R570) / (R531 + R570) |
| **sr** | R800 / R670 |
| **vre1** | R740 / R720 |

The indices are the baseline against which the ANOVA selection is judged. They
are always computed on reflectance, never on the derivative, because their
formulas are defined on reflectance.

### Labels

Training labels come from one attribute column, either as a visual disease
rating (**rating_column=**) or as an explicit class name (**class_column=**).

A rating is interpreted through **pathogen=**, because the two scales differ:

| **pathogen** | Scale | Healthy | Ratings |
|---|---|---|---|
| **fusarium** | 0-4 | 0 | 0 healthy, 1 stunted, 2 chlorotic, 3 withering, 4 dead |
| **rhizoctonia** | 0-7 | 0-3 | 0 healthy, 1 minimally superficial, 2 moderately superficial, 3 advanced superficial, 4 moderate, 5 advanced, 6 severe, 7 terminal |

For **task=identification** the rating is split at that pathogen's healthy
threshold. For **task=quantification** every rating becomes its own severity
class. **task=classification** separates the two pathogens, which no rating can
express, so it requires **class_column=**; healthy plants are dropped from the
training set, as in the source study. The model it fits therefore knows only
the two pathogens, and will label a healthy plant as one of them. Run
**task=identification** first and pass its infected pixels as **mask=**, so
that the pathogen map covers only the plants the first step found infected.

### Quantification

**task=quantification** writes a per-pixel severity class map and reports the
infected-pixel percentage — the share of a plant's own pixels that are not
healthy, which is how the source study expresses severity. With **zones=** (or,
by default, the training vector) the percentage is also reported per plant.
Cross-validation reports IoU per class alongside accuracy, the pair of metrics
the study uses for this task.

### Prediction

**task=prediction** takes several cubes of the same scene in **input=**, in
acquisition order, with their days post inoculation in **dates=**. For each
date the mean reflectance over 830-1000 nm is computed per plant pixel, and an
ordinary least-squares slope is fitted through the series. **output=** is that
slope, in reflectance per day: a negative slope is the gradual near-infrared
decline that the source study found to track infection, while healthy plants
stay flat.

With **model=** as well, the model is applied at every date and
**output_prefix=**_onset records the earliest date at which each pixel was
classified as infected. **output_prefix=** also writes the per-date mean
near-infrared maps.

This is a trend measurement, not a forecast. The source study is explicit that
forecasting disease development would need a temporal model such as an LSTM and
a higher observation frequency than the data supported.

### Models

**save_model=** writes the fitted classifier together with everything needed to
reapply it: the band selection, the PCA, the class names and the sensor's
wavelength grid. **model=** reads it back and applies it to another scene,
which is refused if that scene's wavelength grid differs.

## NOTES

The module expects **reflectance**, not digital numbers. Convert first with
*i.hyper.import* and, for airborne or satellite data, *i.hyper.atcorr*.

The computational region must match the cube; set it with
`g.region raster_3d=<cube>` before running. The whole cube is held in memory, so
a large scene needs the region narrowed to the area of interest.

Cross-validation needs several labelled plants per class. Folds are split by
plant, not by spectrum, whenever a training area contributed more than one mean
spectrum. The augmented spectra of one
plant are not independent observations, and splitting them across folds would
put near-duplicates on both sides of the split and inflate every metric. The
accuracies reported here are therefore conservative compared with a naive
per-spectrum split.

That split is only approximate when plants are few. A fold whose training set
ends up missing a class is skipped, and if no fold survives the module reports
no metrics rather than the near-zero accuracy such a fold would produce. Two
plants per class is not enough; aim for at least **folds=** plants per class.

The source study worked on greenhouse close-range imagery of potted plants with
a Specim IQ (400-1000 nm, 204 bands, 7 nm resolution). Its optimal regions and
its accuracies are properties of that setting. Applying the module to field or
airborne data is reasonable, but the band selection should be re-run on
training data from that setting rather than assumed.

**scikit-learn** is required, and **joblib** for **model=** and
**save_model=**. Both are imported only after the parser has run.

## EXAMPLES

Inspect the cube's coverage of the reference regions:

```sh
g.region raster_3d=beet_cube -p3
i.hyper.beetroot input=beet_cube -i
```

Identify infected plants, training on rated plant polygons:

```sh
i.hyper.beetroot input=beet_cube task=identification \
    training=plants rating_column=rating pathogen=fusarium \
    output=beet_infected probability=beet_infected_p \
    features=anova nbands=40 classifier=knn -m -d \
    report=identification.json
```

Classify the pathogen, restricted to the pixels the first step found infected:

```sh
i.hyper.beetroot input=beet_cube task=classification \
    training=plants class_column=pathogen \
    output=beet_pathogen classifier=knn nbands=40 \
    mask=beet_infected
```

Quantify severity and report the infected-pixel percentage per plant:

```sh
i.hyper.beetroot input=beet_cube task=quantification \
    training=plants rating_column=rating pathogen=fusarium \
    output=beet_severity zones=plants \
    classifier=knn nbands=40 pca=3 -m \
    report=severity.json
```

Train once and apply the model to a later scene:

```sh
i.hyper.beetroot input=beet_cube_d07 task=identification \
    training=plants rating_column=rating save_model=beet_knn.model -m

i.hyper.beetroot input=beet_cube_d20 task=identification \
    model=beet_knn.model output=beet_infected_d20 -m
```

Track the near-infrared decline over a time series:

```sh
i.hyper.beetroot task=prediction \
    input=beet_d07,beet_d10,beet_d13,beet_d16,beet_d20 \
    dates=7,10,13,16,20 \
    model=beet_knn.model \
    output=beet_nir_slope output_prefix=beet_series -m
```

## REFERENCES

Abdalla, A., Todd, O.E., Pennam, S.V.P.K., Hoopes, E., Nguyen, N.T., Dorn,
K.M., Dao, P.D. (2025). All-in-one machine learning framework for early
detection and characterization of sugar beet diseases using hyperspectral
imaging. *Smart Agricultural Technology* 12:101633.
[doi:10.1016/j.atech.2025.101633](https://doi.org/10.1016/j.atech.2025.101633)
(CC BY 4.0)

## SEE ALSO

*[i.hyper.atcorr](i.hyper.atcorr.md),
[i.hyper.cropname](i.hyper.cropname.md),
[i.hyper.import](i.hyper.import.md),
[i.hyper.indices](i.hyper.indices.md),
[i.hyper.specresamp](i.hyper.specresamp.md),
[i.hyper.spectroscopy](i.hyper.spectroscopy.md),
[r3.what](r3.what.md),
[v.to.rast](v.to.rast.md)*

## AUTHORS

Yann Chemin

