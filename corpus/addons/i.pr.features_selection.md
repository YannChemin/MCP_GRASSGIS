# i.pr.features_selection

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.features_selection`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module for feature selection. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| features |  |  |  |  | Input file containing the features (output of i.pr_features). |
| output |  |  |  |  | Name of the output file containing the selected features. |
| npc |  |  |  |  | Number of the principal components to be used for the  |
| svm_kernel |  |  |  | linear | For svm: type of employed kernel. |
| svm_kp |  |  |  |  | For svm: kernel parameter  (Required parameter if you  |
| svm_C |  |  |  |  | For svm: optimization parameter (Required parameter). |
| svm_cost |  |  |  | 0.0 | Cost parameter for the implementation of cost-sensitive procedure(w  |
| fs_type |  |  |  |  | Feature selection method. |
| fs_rfe |  |  |  |  | If you are using the e_rfe method, you have to choose the number of  |
| svm_tol |  |  |  | 0.001 | For svm: tollerance parameter. |
| svm_eps |  |  |  | 0.001 | For svm: epsilon. |
| svm_maxloops |  |  |  | 1000 | For svm: maximum number of optimization steps. |
| svm_verbose |  |  |  | 0 | For svm: if it is set to 1 the number of loops will be printed. |

## Source map

- `main.c`: `main@27`

