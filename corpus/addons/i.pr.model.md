# i.pr.model

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.model`
> **Language**: c, make. Entry point: `main.c`.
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

- `main.c`: `main@27`

