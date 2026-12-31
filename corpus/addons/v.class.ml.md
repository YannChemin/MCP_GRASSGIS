# v.class.ml

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.class.ml`
> **Language**: make, python. Entry point: `v.class.ml.py`.
> **Status**: local source; not necessarily published online.

Classification of a vector maps based on the values in attribute tables

## Interface (from parser directives / C definitions)

Flags:

- `-e` Extract the training set from the vtraining map
- `-n` Export to numpy files
- `-f` Feature importances using extra trees algorithm
- `-b` Balance the training using the class with the minor number of data
- `-o` Optimize the training samples
- `-c` Classify the whole dataset
- `-r` Export the classify results to raster maps
- `-t` Test different classification methods
- `-v` add to test to compute the Bias variance
- `-x` add to test to compute extra parameters like: confusion matrix, ROC, PR
- `-d` Explore the SVC domain
- `-a` append the classification results

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| vector |  | yes |  |  | Name of input vector map |
| vtraining |  | no |  |  | Name of training vector map |
| vlayer | string | no | no |  | layer name or number to use for data |
| tlayer | string | no | no |  | layer number/name for the training layer |
| rlayer | string | no | no |  | layer number/name for the ML results |
| npy_data | string | no | no | data.npy | Data with statistics in npy format. |
| npy_cats | string | no | no | cats.npy | Numpy array with vector cats. |
| npy_cols | string | no | no | cols.npy | Numpy array with columns names. |
| npy_index | string | no | no | indx.npy | Boolean numpy array with training indexes. |
| npy_tdata | string | no | no | training_data.npy | training npy file with training set, default: training_data.npy |
| npy_tclasses | string | no | no | training_classes.npy | training npy file with the classes, default: training_classes.npy |
| npy_btdata | string | no | no | Xbt.npy | training npy file with training set, default: training_data.npy |
| npy_btclasses | string | no | no | Ybt.npy | training npy file with the classes, default: training_classes.npy |
| imp_csv | string | no | no | features_importances.csv | CSV file name with the feature importances rank using extra tree algorithms |
| imp_fig | string | no | no | features_importances.png | Figure file name with feature importances rank using extra tree algorithms |
| scalar | string | no | yes | with_mean,with_std | scaler method, center the data before scaling, if no, not scale at all |
| decomposition | string | no | no |  | choose a decomposition method (PCA, KernelPCA, ProbabilisticPCA, RandomizedPCA, FastICA, TruncatedSVD) and set the parameters using the / to separate the decomposition method from the parameters like: PCA/n_components=98 |
| n_training | integer | no | no |  | Number of random training per class to training the machine learning algorithms |
| pyclassifiers | string | no | no |  | a python file with classifiers |
| pyvar | string | no | no |  | name of the python variable that must be a list of dictionary |
| pyindx | string | no | no |  | specify the index or range of index of the classifiers that you want to use |
| pyindx_optimize | string | no | no |  | Index of the classifiers to optimize the training set |
| nan | string | no | yes | *_skewness:nanmean,*_kurtosis:nanmean | Column pattern:Value or Numpy funtion to use to substitute NaN values |
| inf | string | no | yes | *_skewness:nanmean,*_kurtosis:nanmean | Key:Value or Numpy funtion to use to substitute Inf values |
| neginf | string | no | yes |  | Key:Value or Numpy funtion to use to substitute neginf values |
| posinf | string | no | yes |  | Key:Value or Numpy funtion to use to substitute posinf values |
| csv_test_cls | string | no | no | test_classifiers.csv | csv file name with results of different machine learning scores |
| report_class | string | no | no | classification_report.txt | text file name with the report of different machine learning algorithms |
| svc_c_range | double | no | yes | 1e-2,1e-1,1e0,1e1,1e2,1e3,1e4,1e5,1e6,1e7,1e8 | C value range list to explore SVC domain |
| svc_gamma_range | double | no | yes | 1e-6,1e-5,1e-4,1e-3,1e-2,1e-1,1e0,1e1,1e2,1e3,1e4 | gamma value range list to explore SVC domain |
| svc_kernel_range | string | no | yes | linear,poly,rbf,sigmoid | kernel value range list to explore SVC domain |
| svc_poly_range | string | no | yes |  | polynomial order list to explore SVC domain |
| svc_n_jobs | integer | no | no | 1 | number of jobs to use during the domain exploration |
| svc_c | double | no | no |  | definitive C value |
| svc_gamma | double | no | no |  | definitive gamma value |
| svc_kernel | string | no | no | rbf | definitive kernel value. Available kernel are: 'linear', 'poly', 'rbf', 'sigmoid', 'precomputed' |
| svc_img | string | no | no | domain_%s.svg | filename pattern with the image of SVC parameter |
| rst_names | string | no | no | %s | filename pattern for raster |

## Source map

- `features.py`: `tocsv@21`, `importances@25`
- `ml_functions.py`: `print_cols@56`, `print_test@66`, `accuracy@79`, `test_classifier@100`, `run_classifier@114`, `reduce_cls@125`, `balance_cls@133`, `balance@138`, `optimize_training@150`, `plot_bias_variance@192`, `plot_confusion_matrix@252`, `plot_pr@270`, `plot_ROC@283`, `bias_variance_analysis@300`, `extra_analysis@333`, `plot_extra@384`, `explorer_clsfiers@413`, `explorer_clsfiers_old@472`, `plot_grid@487`, `explore_SVC@523`
- `npy2table.py`: `export2sqlite@22`, `export2onesqlite@40`, `create_tab@54`, `export_results@74`
- `sqlite2npy.py`: `cpdata@21`, `save2npy@37`, `load_from_npy@121`
- `test_rpc.py`: `add_points@13`
- `training_extraction.py`: `update_lines@30`, `update_areas@46`, `find_lines@70`, `find_area@84`, `make_new_table@103`, `check_balance@125`, `extract_training_array@146`, `get_layer_num_name@152`, `extract_training@165`
- `v.class.ml.py`: `load_decompositions@388`, `get_indexes@413`, `get_colors@428`, `convert@435`, `get_rules@446`, `find_special_cols@454`, `substitute@479`, `extract_classes@499`, `main@506`

## Documentation found in the project

<!-- source: v.class.ml.html -->

## DESCRIPTION

**v.class.ml** uses machine-learning algorithms to classify a vector maps based on the values of its attribute table. The module uses different machine-learning libraries available for python at the moment uses: [scikit-learn](https://scikit-learn.org/) (package name may be "python-scikit-learn") and [MLPY](https://mlpy.sourceforge.net/), but should be possible to add easily other python libraries. The module is though to be use in a modular way, using the flags it is possible to define which independent tasks should be execute.

### Flags:

**-e**  
Extract the training set from a vector map (vtraining).

**-n**  
Store: attribute table data, columns names, categories training data, training index to a numpy binary files.

**-f**  
Rank feature importances using a [ExtraTreesClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.ExtraTreesClassifier.html) algorithm.

**-b**  
Balance the training using the class with the minor number of training samples or the parameter set in n_training.

**-o**  
Optimize a balanced training dataset using the class with the minor number of training samples or the parameter set in n_training.

**-c**  
Classify the whole dataset.

**-r**  
Export machine-learning results to raster maps.

**-t**  
Test several machine-learning algorithms on your dataset.

**-v**  
Test also the bias variance.

**-x**  
Compute also extra parameters to evaluate different algorithms like: confusion matrix, ROC, PR.

**-d**  
Explore the Support Vector Classification (SVC) domain.

### Input parameters:

The *vector* parameter is the input vector map. The input vector map must be prepared with [v.category](https://grass.osgeo.org/grass-stable/manuals/grass.osgeo.org/grass-stable/manuals/v.category.html) to copy the categories to all the layers that will be created.

The *vtraining* parameter is a vector input map that can be used to select the training areas. Currently only supervised classification is implemented so this parameter is mandatory. The training vector map can be generated using the GRASS standard tool for supervised classification [g.gui.iclass](https://grass.osgeo.org/grass-stable/manuals/g.gui.iclass.html).

The *vlayer* parameter is the layer name or number of the attribute tables with the data that must be used as input for the machine-learning algorithms.

The *tlayer* parameter is the layer name or number of the attribute tables where are or will be stored the training data for the machine-learning algorithms.

The *rlayer* parameter is the layer name or number the attribute tables where will be stored the machine-learning results.

The *npy_data* parameter is a string with the path to define where the binary [numpy](http://www.numpy.org//) files containing the complete dataset will be saved.

The *npy_cats* parameter is a string with the path to define where the binary numpy files containing the vector categories will be saved.

The *npy_cols* parameter is a string with the path to define where the binary numpy files containing the column names of the data attribute table will be saved.

The *npy_index* parameter is a string with the path to define where the binary numpy files containing a boolean array to say if the category is used or not as training.

The *npy_tdata* parameter is a string with the path to define where the binary numpy files containing a training data array will be saved.

The *npy_tclasses* parameter is a string with the path to define where the binary numpy files containing the training classes will be saved.

The *npy_btdata* parameter as npy_tdata but only for a balance dataset.

The *npy_btclasses* parameter as npy_tclasses but only for a balance dataset.

The *imp_csv* parameter is a string with the path to define where a CSV file containing the rank of the feature importances should be save.

The *imp_fig* parameter is a string with the path to define where a figure file containing the rank of the feature importances should be save.

The *scalar* parameter is a string with scaler methods that will be apply to pre-process the data. Two main methods are available: with_mean, with_std. This is a quite common task therefore the default parameter apply both methods.

The *decomposition* parameter is a string with scaler methods that will be apply to pre-process the data. The main decomposition methods available are: [PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html), [KernelPCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.KernelPCA.html), [ProbabilisticPCA](https://web.archive.org/web/20150621181931/https://scikit-learn.org/0.14/modules/generated/sklearn.decomposition.ProbabilisticPCA.html), [RandomizedPCA](https://scikit-learn.org/0.17/modules/generated/sklearn.decomposition.RandomizedPCA.html), [FastICA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.FastICA.html), [TruncatedSVD](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html). Each of this methods could take several parameters. Use "\|" as separator between the decomposition method name and its options, using the "," to separate the options. For examples imagine that we want to decompose using the KernelPCA method with 10 number of components and using a linear kernel, so the correct string is: "KernelPCA\|n_components=10,kernel=linear"

The *n_training* parameter is an integer with the number of training that must be use per class. Some machine-learning methods are sensitive if the training dataset is balanced or not. As default all the training will be used.

The *pyclassifiers* parameter is a file path to a python file containing a list of dictionary to define classifiers class and options. See an example of the [default classifiers](https://github.com/OSGeo/grass-addons/blob/grass8/src/vector/v.class.ml/ml_classifiers.py) used by the **v.class.ml** module.

The *pyvar* parameter is a string with the python variable name defined in the pyclassifiers file.

The *pyindx* parameter is a string with the indexes of the classifiers that will be used. In the string you could define a range using the minus character, or list the index usig the comma as separator, or combine both options together. For example: '1-5,34-36,40' it means that only classifiers with index: 1, 2, 3, 4, 5, 34, 35, 36 and 40 will be used.

The *pyindx_optimize* parameter is a integer with the classifier index that will be used to optimize a balance training dataset. This option is used only if optimize is true otherwise will be ignored.

The *nan* parameter is a string that allows user to define for each column in the attribute table which value or function should be used to substitute NaN values. The syntax could be: 'col0:9999,col1:9999'. The column name could be also a pattern, so it is possible to define a rule like: '\*\_mean:nanmean,\*\_max:nanmax' that substitute in all the columns that finish with '\_mean' the mean value of the column and for column that end with '\_max' the maximum value. This operation is needed because machine-learning algorithms are not able to handle nan, inf, neginf, and posinf values.

The *inf* parameter is similar to nan, but instead of substituting nan values the rules will be applied for infinite values.

The *neginf* parameter is similar to nan, but instead of substituting nan values the rules will be applied for negative infinite values.

The *posinf* parameter is similar to nan, but instead of substituting nan values the rules will be applied for positive infinite values.

The *csv_test_cls* parameter is the file name/path where the results of the classification test will be written.

The *report_class* parameter is the file name/path where a summary for each machine learning algorithms will be written.

The *svc_c_range* parameter is a range of C values that will be used when exploring the domain of the Support Vector Machine algorithms.

The *svc_gamma_range* parameter is a range of gamma values that will be used when exploring the domain of the Support Vector Machine algorithms.

The *svc_kernel_range* parameter is a range of kernel values that will be used when exploring the domain of the Support Vector Machine algorithms.

The *svc_n_jobs* parameter is an integer with the number of process that will be used during the domain exploration of Support Vector Machine algorithms.

The *svc_img* parameter is the file name/path pattern of the image that will be generated from the domain exploration.

The *svc_c* parameter is the definitive C value that will be used for final classification.

The *svc_gamma* parameter is the definitive gamma value that will be used for final classification.

The *svc_kernel* parameter is the definitive kernel value that will be used for final classification.

The *rst_names* parameter is the name pattern that will be use to generate the output raster map for each algorithm.

## SEE ALSO

*[v.class.mlpy](v.class.mlpy.html)* (a simpler module for vector classification which uses *mlpy*)

## AUTHOR

Pietro Zambelli, University of Trento

<!-- source: v.class.ml.md -->

## DESCRIPTION

**v.class.ml** uses machine-learning algorithms to classify a vector
maps based on the values of its attribute table. The module uses
different machine-learning libraries available for python at the moment
uses: [scikit-learn](https://scikit-learn.org/) (package name may be
"python-scikit-learn") and [MLPY](https://mlpy.sourceforge.net/), but
should be possible to add easily other python libraries. The module is
though to be use in a modular way, using the flags it is possible to
define which independent tasks should be execute.

### Flags

- **-e**  
    Extract the training set from a vector map (vtraining).
- **-n**  
    Store: attribute table data, columns names, categories training
    data, training index to a numpy binary files.
- **-f**  
    Rank feature importances using a
    [ExtraTreesClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.ExtraTreesClassifier.html)
    algorithm.
- **-b**  
    Balance the training using the class with the minor number of
    training samples or the parameter set in n\_training.
- **-o**  
    Optimize a balanced training dataset using the class with the minor
    number of training samples or the parameter set in n\_training.
- **-c**  
    Classify the whole dataset.
- **-r**  
    Export machine-learning results to raster maps.
- **-t**  
    Test several machine-learning algorithms on your dataset.
- **-v**  
    Test also the bias variance.
- **-x**  
    Compute also extra parameters to evaluate different algorithms like:
    confusion matrix, ROC, PR.
- **-d**  
    Explore the Support Vector Classification (SVC) domain.

### Input parameters

The *vector* parameter is the input vector map. The input vector map
must be prepared with
[v.category](https://grass.osgeo.org/grass-stable/manuals/grass.osgeo.org/grass-stable/manuals/v.category.html)
to copy the categories to all the layers that will be created.

The *vtraining* parameter is a vector input map that can be used to
select the training areas. Currently only supervised classification is
implemented so this parameter is mandatory. The training vector map can
be generated using the GRASS standard tool for supervised classification
[g.gui.iclass](https://grass.osgeo.org/grass-stable/manuals/g.gui.iclass.html).

The *vlayer* parameter is the layer name or number of the attribute
tables with the data that must be used as input for the machine-learning
algorithms.

The *tlayer* parameter is the layer name or number of the attribute
tables where are or will be stored the training data for the
machine-learning algorithms.

The *rlayer* parameter is the layer name or number the attribute tables
where will be stored the machine-learning results.

The *npy\_data* parameter is a string with the path to define where the
binary [numpy](http://www.numpy.org//) files containing the complete
dataset will be saved.

The *npy\_cats* parameter is a string with the path to define where the
binary numpy files containing the vector categories will be saved.

The *npy\_cols* parameter is a string with the path to define where the
binary numpy files containing the column names of the data attribute
table will be saved.

The *npy\_index* parameter is a string with the path to define where the
binary numpy files containing a boolean array to say if the category is
used or not as training.

The *npy\_tdata* parameter is a string with the path to define where the
binary numpy files containing a training data array will be saved.

The *npy\_tclasses* parameter is a string with the path to define where
the binary numpy files containing the training classes will be saved.

The *npy\_btdata* parameter as npy\_tdata but only for a balance
dataset.

The *npy\_btclasses* parameter as npy\_tclasses but only for a balance
dataset.

The *imp\_csv* parameter is a string with the path to define where a CSV
file containing the rank of the feature importances should be save.

The *imp\_fig* parameter is a string with the path to define where a
figure file containing the rank of the feature importances should be
save.

The *scalar* parameter is a string with scaler methods that will be
apply to pre-process the data. Two main methods are available:
with\_mean, with\_std. This is a quite common task therefore the default
parameter apply both methods.

The *decomposition* parameter is a string with scaler methods that will
be apply to pre-process the data. The main decomposition methods
available are:
[PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html),
[KernelPCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.KernelPCA.html),
[ProbabilisticPCA](https://web.archive.org/web/20150621181931/https://scikit-learn.org/0.14/modules/generated/sklearn.decomposition.ProbabilisticPCA.html),
[RandomizedPCA](https://scikit-learn.org/0.17/modules/generated/sklearn.decomposition.RandomizedPCA.html),
[FastICA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.FastICA.html),
[TruncatedSVD](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html).
Each of this methods could take several parameters. Use "|" as separator
between the decomposition method name and its options, using the "," to
separate the options. For examples imagine that we want to decompose
using the KernelPCA method with 10 number of components and using a
linear kernel, so the correct string is:
"KernelPCA|n\_components=10,kernel=linear"

The *n\_training* parameter is an integer with the number of training
that must be use per class. Some machine-learning methods are sensitive
if the training dataset is balanced or not. As default all the training
will be used.

The *pyclassifiers* parameter is a file path to a python file containing
a list of dictionary to define classifiers class and options. See an
example of the [default
classifiers](https://github.com/OSGeo/grass-addons/blob/grass8/src/vector/v.class.ml/ml_classifiers.py)
used by the **v.class.ml** module.

The *pyvar* parameter is a string with the python variable name defined
in the pyclassifiers file.

The *pyindx* parameter is a string with the indexes of the classifiers
that will be used. In the string you could define a range using the
minus character, or list the index usig the comma as separator, or
combine both options together. For example: '1-5,34-36,40' it means that
only classifiers with index: 1, 2, 3, 4, 5, 34, 35, 36 and 40 will be
used.

The *pyindx\_optimize* parameter is a integer with the classifier index
that will be used to optimize a balance training dataset. This option is
used only if optimize is true otherwise will be ignored.

The *nan* parameter is a string that allows user to define for each
column in the attribute table which value or function should be used to
substitute NaN values. The syntax could be: 'col0:9999,col1:9999'. The
column name could be also a pattern, so it is possible to define a rule
like: '\*\_mean:nanmean,\*\_max:nanmax' that substitute in all the
columns that finish with '\_mean' the mean value of the column and for
column that end with '\_max' the maximum value. This operation is needed
because machine-learning algorithms are not able to handle nan, inf,
neginf, and posinf values.

The *inf* parameter is similar to nan, but instead of substituting nan
values the rules will be applied for infinite values.

The *neginf* parameter is similar to nan, but instead of substituting
nan values the rules will be applied for negative infinite values.

The *posinf* parameter is similar to nan, but instead of substituting
nan values the rules will be applied for positive infinite values.

The *csv\_test\_cls* parameter is the file name/path where the results
of the classification test will be written.

The *report\_class* parameter is the file name/path where a summary for
each machine learning algorithms will be written.

The *svc\_c\_range* parameter is a range of C values that will be used
when exploring the domain of the Support Vector Machine algorithms.

The *svc\_gamma\_range* parameter is a range of gamma values that will
be used when exploring the domain of the Support Vector Machine
algorithms.

The *svc\_kernel\_range* parameter is a range of kernel values that will
be used when exploring the domain of the Support Vector Machine
algorithms.

The *svc\_n\_jobs* parameter is an integer with the number of process
that will be used during the domain exploration of Support Vector
Machine algorithms.

The *svc\_img* parameter is the file name/path pattern of the image that
will be generated from the domain exploration.

The *svc\_c* parameter is the definitive C value that will be used for
final classification.

The *svc\_gamma* parameter is the definitive gamma value that will be
used for final classification.

The *svc\_kernel* parameter is the definitive kernel value that will be
used for final classification.

The *rst\_names* parameter is the name pattern that will be use to
generate the output raster map for each algorithm.

## SEE ALSO

*[v.class.mlpy](v.class.mlpy.md)* (a simpler module for vector
classification which uses *mlpy*)

## AUTHOR

Pietro Zambelli, University of Trento

