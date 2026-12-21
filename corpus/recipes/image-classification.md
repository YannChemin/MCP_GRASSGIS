# Image classification: i.cluster/i.maxlik, scikit-learn via r.learn.*, i.segment, r.kappa

Two honest tracks: the classic unsupervised→signature→maximum-likelihood chain
(`i.cluster` + `i.gensig`/`i.maxlik`) and modern supervised ML through
scikit-learn (`r.learn.ml`, `r.learn.train`+`r.learn.predict` — all verified present
in this 8.6.0dev install). Segmentation with `i.segment`, accuracy with `r.kappa`
(including its `format=json` mode, which most tutorials miss).

## Track A: unsupervised clustering → maximum likelihood

```bash
# All classifiers consume an imagery group (refactored in 8.x: i.group handles
# subgroups via its subgroup= parameter; there is no i.subgroup module anymore)
i.group group=s2 subgroup=cls input=sref_blue,sref_green,sref_red,sref_nir,sref_swir1,sref_swir12
i.group group=s2 subgroup=vis_redge input=sref_red,sref_nir,sref_rededge

i.cluster group=s2 subgroup=vis_redge signaturefile=sig_isodata \
          classes=12 sample=20,20 iterations=30 convergence=98. separation=0.0 \
          reportfile=cluster_report.txt

i.maxlik group=s2 subgroup=vis_redge signaturefile=sig_isodata \
         output=cls_unsup reject=cls_reject
```

For *supervised* maxlik, digitize/pick training cells into a CELL raster (labels =
class values), then `i.gensig trainingmap=training group=s2 subgroup=... signaturefile=sig_sup`
and run `i.maxlik` with those signatures. `reject=` gives the reject threshold per
cell — use it to quarantine low-confidence pixels before accuracy assessment.

## Track B: scikit-learn inside GRASS

One-shot (train+predict, supports cross-validation and probability output):

```bash
r.learn.ml group=s2 trainingmap=training_rf output=rf_class \
           classifier=RandomForestClassifier n_estimators=500 n_jobs=8 \
           cv=10 -f fimp_file=featimp.csv preds_file=cv_preds.csv
r.learn.ml group=s2 trainingmap=training_rf output=rf_prob \
           classifier=RandomForestClassifier n_estimators=300 -p        # class probs
```

Split train/predict (reproducible models as artifacts; `r.learn.predict` verified here):

```bash
r.learn.train  group=s2 training_map=training_rf model_name=RandomForestClassifier \
               n_estimators=500 save_model=rf_model.gz random_state=42 -f fimp_file=featimp.csv
r.learn.predict group=s2 load_model=rf_model.gz output=rf_class chunksize=200000
```

`training_map` must be a *labeled raster* (use `v.to.rast use=attr
attribute_column=class_id` on digitized polygons or `r.random`/`r.sample.category`
(addon) samples). `training_points` + `field=col` works on vector point training sets.

## Segmentation (OBIA) with i.segment

```bash
i.group group=s2b input=sref_red,sref_nir,sref_swir1
i.segment group=s2b output=objects threshold=0.03 method=region_growing \
          minsize=10 goodness=seg_goodness memory=4000 iterations=20
# Object features as rasters for the classifier; segment summaries via
# the addons i.segment.stats / r.object.geometry (install with g.extension)
```

`threshold` (0–1) is the single sensitive parameter: too low → whole scene is one
object; too high → one object per pixel. Sweep it before any classification
(`i.segment.uspo` addon automates that search). `-d` switches to 8-neighborhood.

## Accuracy assessment with r.kappa

```bash
# classification and reference must be same grid/extent (both CELL)
r.kappa classification=rf_class reference=validation format=json output=kappa.json
r.kappa classification=rf_class reference=validation -w        # wide, per-class table
```

Reference data must be independent of training data — evaluating on `training_rf`
(the same pixels you fitted) yields a flattering, meaningless kappa. Hold out
pixels spatially (block CV is available in `r.learn.ml` via `cvtype=`/`group_raster=`),
not just randomly.

## Pitfalls

- **Groups, not map lists.** `i.cluster`/`i.maxlik`/`r.learn.*` consume `i.group`
  imagery groups. Bands must share the exact current region & resolution — group
  members on different grids fail late or sample misaligned stacks.
- **Signature files are not portable across `i.cluster` parameterizations.** Re-run
  `i.cluster` whenever classes, sample, or the group changes; stale `sig_isodata`
  files are silently reused if you forget to regenerate.
- **`i.maxlik` class numbering** follows the signature file order, not your legend.
  Never assume class 3 is forest; map labels with `r.category` from your training map.
- **r.learn.* scales per-image-group**: feature standardization (`-s`) matters for
  SVM/KNN/LogisticRegression and is a no-op-ish for trees — but leave it off when
  predicting with a model trained without it (feature drift breaks the saved model).
- **Memory**: `r.learn.ml` builds the training matrix in RAM; 30+ bands × wide
  region × fine grid explodes fast. Train on a representative subset region or use
  `r.learn.train` + `r.learn.predict chunksize=`.
- **Class imbalance**: `r.learn.ml -b` (class weights) or stratified sampling with
  `r.sample.category`; raw pixel-majority training makes rare classes vanish.
- **Region again**: classification output inherits the current region, not the
  imagery extent. Set `g.region raster=<one band>` before every run of the chain.

## Sources

- https://grass.osgeo.org/grass-stable/manuals/addons/r.learn.ml.html
- https://stevenpawley.github.io/r.learn.ml2/ (and /grass_example.html)
- https://baharmon.github.io/tutorials/ecology/random-forest.html
- https://ncsu-geoforall-lab.github.io/gis-584-uas-course/course/topics/topic_6_change_detection/assignments/assignment_6a.html
- https://www.spatial-ecology.net/docs/build/html/GRASS/SDM1_MWood_GRASSmodel.html
- /usr/local/grass86/docs/html/i.cluster.html, i.maxlik.html, i.gensig.html, i.segment.html, r.kappa.html, r.learn.train.html, r.learn.predict.html
