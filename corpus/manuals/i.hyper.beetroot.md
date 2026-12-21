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
