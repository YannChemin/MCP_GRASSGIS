# i.ann.maskrcnn.detect

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.ann.maskrcnn`
> **Language**: make, python. Entry point: `i.ann.maskrcnn.detect/i.ann.maskrcnn.detect.py`.
> **Status**: local source; not necessarily published online.

Detect features in images using a Mask R-CNN model

## Interface (from parser directives / C definitions)

Flags:

- `-e` External georeferencing in the images folder (when using images_directory)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| band1 | string |  |  |  | Name of raster maps to use for detection as the first band (divided by ",") |
| band2 | string |  |  |  | Name of raster maps to use for detection as the second band (divided by ",") |
| band3 | string |  |  |  | Name of raster maps to use for detection as the third band (divided by ",") |
| images_directory |  | no |  |  | Path to a directory with external images to detect |
| images_format | string |  |  |  | .jpg, .tiff, .png, etc. |
| model | string | yes | no |  | Path to the .h5 file containing the model |
| classes | string | yes | yes |  | Names of classes separated with "," |
| output_type | string | no |  | area | Type of output |

## Source map

- `i.ann.maskrcnn.detect/i.ann.maskrcnn.detect.py`: `main@98`, `external_georeferencing@297`, `copy_georeferencing@337`, `apply_mask@352`, `parse_instances@372`
- `i.ann.maskrcnn.train/i.ann.maskrcnn.train.py`: `main@178`
- `maskrcnnlib/model.py`: `log@48`, `compute_backbone_shapes@82`, `identity_block@112`, `conv_block@153`, `resnet_graph@216`, `apply_box_deltas_graph@269`, `clip_boxes_graph@293`, `log2_graph@408`, `overlaps_graph@532`, `detection_targets_graph@562`, `refine_detections_graph@768`, `rpn_graph@920`, `build_rpn_model@977`, `fpn_classifier_graph@1005`, `build_fpn_mask_graph@1073`, `smooth_l1_loss@1136`, `rpn_class_loss_graph@1146`, `rpn_bbox_loss_graph@1171`, `mrcnn_class_loss_graph@1199`, `mrcnn_bbox_loss_graph@1235`, `mrcnn_mask_loss_graph@1269`, `load_image_gt@1315`, `build_detection_targets@1434`, `build_rpn_targets@1596`, `generate_random_rois@1706`, `data_generator@1776`, `compose_image_meta@3138`, `parse_image_meta@3164`, `parse_image_meta_graph@3188`, `mold_image@3212`, `unmold_image@3220`, `trim_zeros_graph@3230`, `batch_pack_graph@3242`, `norm_boxes_graph@3252`, `denorm_boxes_graph@3269`
- `maskrcnnlib/utils.py`: `extract_bboxes@38`, `compute_iou@64`, `compute_overlaps@85`, `compute_overlaps_masks@104`, `non_max_suppression@126`, `apply_box_deltas@163`, `box_refinement_graph@187`, `box_refinement@213`, `resize_image@437`, `resize_mask@543`, `minimize_mask@565`, `expand_mask@585`, `mold_mask@604`, `unmold_mask@608`, `generate_anchors@632`, `generate_pyramid_anchors@671`, `trim_zeros@700`, `compute_matches@710`, `compute_ap@777`, `compute_ap_range@828`, `compute_recall@869`, `batch_slice@894`, `norm_boxes@930`, `denorm_boxes@947`, `resize@964`

