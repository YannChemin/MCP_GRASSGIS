# i.pr.model

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.pr`
> **Language**: c, make, perl. Entry point: `i.pr.model/main.c`.
> **Status**: local source; not necessarily published online.

Module to generate model from features file. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| features |  |  |  |  | Input file containing the features (output of i.pr_features). |
| model |  |  |  |  | Name of the output file containing the model. |
| validation |  |  |  |  | Input file containing other features for the training\n\t\t\tand for  |
| test |  |  |  |  | Input file containing other features for the evaluation of  |
| npc |  |  |  |  | Number of the principal components to be used for the  |
| bagging |  |  |  | 0 | Number of bagging models.\n\t\t\tIf bagging = 0 the classical model  |
| boosting |  |  |  | 0 | Number of boosting models.\n\t\t\tIf boosting = 0 the classical model  |
| reg |  |  |  | 0 | Number of misclassification ratio intervals. |
| misclass_ratio |  |  |  | 1.00 | For regularized AdaBoost: misclassification ratio for\n\t\t\thard  |
| reg_verbose |  |  |  | 0 | For regularized AdaBoost:\n\t\t\t- if it is set = 1 the current value  |
| progressive_error |  |  |  | 0 | Progressive estimate of the model error\n\t\t\tincreasing the number  |
| cost_boosting |  |  |  | 1.0 | Cost parameter for the implementation of cost-sensitive procedure(w  |
| weights_boosting |  |  |  | 0 | For boosting: if weights_boosting = 1, a file  |
| parallel_boosting |  |  |  | 0 | For boosting: number of true boosting steps for parallel  |
| soft_margin_boosting |  |  |  | 0 | For boosting: if soft_margin_boosting = 1, sof  |
| tree_stamps |  |  |  | 0 | For trees: if tree_stamps = 1, a single split tree  |
| tree_minsize |  |  |  | 0 | For trees: minimum number of examples containined\n\t\t\tinto a node  |
| tree_costs |  |  |  |  | For trees: misclassification costs for each class |
| svm_kernel |  |  |  | linear | For svm: type of employed kernel. |
| svm_kp |  |  |  |  | For svm: kernel parameter (Required parameter if you  |
| svm_C |  |  |  |  | For svm: optimization parameter (Required parameter). |
| svm_cost |  |  |  | 0.0 | Cost parameter for the implementation of cost-sensitive procedure(w  |
| svm_tol |  |  |  | 0.001 | For svm: tollerance parameter. |
| svm_eps |  |  |  | 0.001 | For svm: epsilon. |
| svm_l1o |  |  |  | 0 | For svm: leave 1 out error estimate. |
| svm_maxloops |  |  |  | 1000 | For svm: maximum number of optimization steps. |
| svm_verbose |  |  |  | 0 | For svm: if it is set to 1 the number of loops will be printed. |
| nn_k |  |  |  | 1 | For nn: Number of neighbor to be considered during the test phase. |

## Source map

- `PRLIB/blob.c`: `in_blob@57`
- `PRLIB/bootstrap.c`: `Bootsamples@15`, `Bootsamples_rseed@64`
- `PRLIB/dist.c`: `squared_distance@12`, `euclidean_distance@30`, `scalar_product@48`, `euclidean_norm@64`
- `PRLIB/eigen.c`: `tred2@18`, `tqli@96`, `eigen_of_double_matrix@164`, `eigsrt@199`
- `PRLIB/entropy.c`: `Entropy@12`, `Clog@31`, `histo@39`, `histo1@52`
- `PRLIB/features.c`: `compute_features@15`, `write_features@332`, `standardize_features@540`, `write_header_features@593`, `read_features@722`, `read_header_features@1003`
- `PRLIB/getline.c`: `GetLine@13`
- `PRLIB/gm.c`: `compute_covar@89`, `compute_mean@112`, `write_gm@128`, `test_gm@202`, `compute_test_gm@289`, `predict_gm_multiclass@311`, `predict_gm_2class@374`
- `PRLIB/integration.c`: `trapzd@22`, `trapzd1@49`, `trapzd2@78`, `qtrap@107`, `qtrap1@130`, `qtrap2@156`
- `PRLIB/lu.c`: `ludcmp@18`, `lubksb@82`, `inverse_of_double_matrix@113`, `determinant_of_double_matrix@151`
- `PRLIB/matrix.c`: `transpose_double_matrix@78`, `double_matrix_to_vector@103`
- `PRLIB/nn.c`: `write_nn@41`, `test_nn@202`
- `PRLIB/open.c`: `open_new_CELL@13`, `open_new_DCELL@38`
- `PRLIB/pca.c`: `inizialize_pca@14`, `write_pca@34`, `read_pca@55`
- `PRLIB/percent.c`: `percent@13`
- `PRLIB/random.c`: `ran1@25`, `gasdev@65`, `expdev@93`, `gamdev@98`
- `PRLIB/read_models.c`: `read_bsvm@113`, `read_btree@144`, `read_tree@174`, `read_svm@239`, `read_gm@317`, `read_nn@381`
- `PRLIB/soft_margin_boosting.c`: `maximize@15`
- `PRLIB/sort.c`: `shell@19`, `indexx_1@48`, `indexx@75`
- `PRLIB/stats.c`: `mean_of_double_array@21`, `var_of_double_array@38`, `sd_of_double_array@64`, `var_of_double_array_given_mean@90`, `sd_of_double_array_given_mean@112`, `auto_covariance_of_2_double_array@252`, `covariance_of_double_matrix@276`, `entropy@305`, `gaussian_kernel@322`, `squared_gaussian_kernel@341`, `min@360`, `max@375`
- `PRLIB/svm.c`: `svm_smo@171`, `learned_func_linear@229`, `learned_func_nonlinear@242`, `rbf_kernel@256`, `dot_product_func@270`, `examineExample@281`, `takeStep@346`, `estimate_cv_error@791`, `write_svm@911`, `test_svm@1016`, `predict_svm@1092`, `predict_bsvm@1499`, `test_bsvm@1527`, `dot_product@1724`
- `PRLIB/test.c`: `probks@91`, `probks2@112`, `normal_distribution@135`, `cumulative_normal_distribution@148`, `gammln@164`, `betacf@186`, `betai@223`
- `PRLIB/training.c`: `inizialize_training@15`, `read_training@37`
- `PRLIB/tree.c`: `write_tree@323`, `test_regularized_boosting@915`, `write_bagging_boosting_tree@1219`, `predict_tree_multiclass@1306`, `predict_tree_2class@1330`, `test_tree@1362`, `predict_btree_2class@1449`, `test_btree@1505`, `test_btree_progressive@1595`, `predict_btree_2class_progressive@1705`
- `PRLIB/write_matrix.c`: `write_matrix@4`
- `i.pr.blob/main.c`: `main@27`
- `i.pr.classify/main.c`: `main@29`
- `i.pr.features/main.c`: `main@27`
- `i.pr.features_additional/main.c`: `main@29`, `generate_features@136`
- `i.pr.features_extract/main.c`: `main@31`, `read_selection@156`
- `i.pr.features_selection/main.c`: `main@27`
- `i.pr.model/main.c`: `main@27`
- `i.pr.sites_aggregate/main.c`: `main@30`
- `i.pr.statistics/cell.c`: `Dcell@25`
- `i.pr.statistics/main.c`: `main@36`, `pearsn@485`, `erfcc@520`
- `i.pr.subsets/main.c`: `main@29`
- `i.pr.subsets/old/main_orig.c`: `main@9`
- `i.pr.subsets/old/main_orig_2.c`: `main@9`
- `i.pr.training/conv.c`: `view_to_col@2`, `view_to_row@7`, `col_to_view@12`, `row_to_view@17`, `northing_to_row@34`, `easting_to_col@39`, `from_screen_to_geo@44`
- `i.pr.training/graphics.c`: `makeview@6`, `Init_graphics2@43`, `Init_graphics@86`, `Outline_box@129`, `Text_width@138`, `Uparrow@159`, `Downarrow@168`, `exit_button@261`, `info_button@274`
- `i.pr.training/main.c`: `main@12`
- `i.pr.training/mouse.c`: `Mouse_pointer@4`
- `i.pr.training/points.c`: `display_one_point@5`, `dot@16`, `point_in_view@34`, `rectangle@45`, `point@54`
- `i.pr.training/sites.c`: `read_points_from_file@6`
- `i.pr.training/title.c`: `display_title@5`
- `i.pr.training/view.c`: `In_view@31`, `Erase_view@37`, `magnification@43`
- `i.pr.training/write_map.c`: `write_map@7`
- `i.pr.uxb/main.c`: `main@30`

