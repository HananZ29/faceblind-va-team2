# P1 held-out test results (run at `c4ac74a`)

P1 independent evaluation (official: False; decision 0010 Proposed at run time). 5463 test windows, 200 clips, seeds W32-s0, W32-s1, W32-s2. Fusion weight frozen on val: {'mvitv2_s': {'W32-s0': 0.5, 'W32-s1': 0.5, 'W32-s2': 0.5}}. Val re-check max |Δp| 0.0.

## Models (same windows)

| Model | Val macro-F1 | Test macro-F1 | Test 95 % CI (clip bootstrap, per seed) | Test acc. | Test − val |
|---|---|---|---|---|---|
| Keypoint ST-GCN W32 | 0.724 ± 0.003 | 0.704 ± 0.009 | 0.674–0.735; 0.675–0.740; 0.657–0.725 | 0.717 | -0.019 |
| RGB MViTv2-S (heads blurred) | 0.840 | 0.853 | 0.839–0.864 | 0.873 | +0.013 |
| Late fusion w = 0.5 | 0.857 ± 0.001 | 0.870 ± 0.004 | 0.859–0.886; 0.856–0.884; 0.850–0.878 | 0.884 | +0.013 |

## Paired differences (macro-F1, paired clip bootstrap, 95 %)

| Contrast | Val (per seed) | Test (per seed) | Test CIs all exclude 0 |
|---|---|---|---|
| RGB − keypoint | +0.118 (0.102–0.141); +0.113 (0.096–0.139); +0.118 (0.101–0.143) | +0.145 (0.121–0.177); +0.141 (0.115–0.176); +0.159 (0.131–0.193) | yes |
| fusion − RGB | +0.017 (0.007–0.026); +0.019 (0.011–0.025); +0.016 (0.007–0.026) | +0.021 (0.013–0.028); +0.018 (0.008–0.026); +0.013 (0.003–0.021) | yes |
| fusion − keypoint | +0.136 (0.120–0.155); +0.132 (0.116–0.154); +0.134 (0.119–0.158) | +0.166 (0.145–0.192); +0.160 (0.137–0.186); +0.172 (0.149–0.199) | yes |

## Per class, test F1 (mean over seeds; val in brackets)

| Class | Keypoint ST-GCN W32 | RGB MViTv2-S (heads blurred) | Late fusion w = 0.5 |
|---|---|---|---|
| pick_up | 0.681 (0.722) | 0.820 (0.824) | 0.838 (0.848) |
| put_down | 0.673 (0.714) | 0.791 (0.803) | 0.815 (0.830) |
| carry | 0.632 (0.666) | 0.798 (0.736) | 0.817 (0.754) |
| transfer | 0.567 (0.650) | 0.698 (0.644) | 0.762 (0.701) |
| enter | 0.755 (0.755) | 0.936 (0.945) | 0.933 (0.946) |
| exit | 0.746 (0.756) | 0.934 (0.944) | 0.935 (0.943) |
| sit_down | 0.816 (0.791) | 0.932 (0.918) | 0.935 (0.925) |
| stand_up | 0.763 (0.735) | 0.914 (0.904) | 0.925 (0.912) |

## Test by person height (macro-F1, mean over seeds)

| Height | n | Keypoint ST-GCN W32 | RGB MViTv2-S (heads blurred) | Late fusion w = 0.5 | RGB − keypoint |
|---|---|---|---|---|---|
| <50 px | 899 | 0.327 | 0.757 | 0.732 | +0.430 |
| 50-100 px | 1339 | 0.708 | 0.855 | 0.869 | +0.148 |
| 100-200 px | 1369 | 0.706 | 0.834 | 0.855 | +0.127 |
| >=200 px | 1856 | 0.759 | 0.859 | 0.881 | +0.100 |

## Test by site (macro-F1 / accuracy, mean over seeds)

Macro-F1 averages over every class a model predicts, so a site with few classes present is low whenever a model predicts absent classes: read accuracy there.

| Site | n | classes present | Keypoint ST-GCN W32 | RGB MViTv2-S (heads blurred) | Late fusion w = 0.5 |
|---|---|---|---|---|---|
| admin | 168 | 2 | 0.263 / 0.917 | 0.982 / 0.982 | 0.982 / 0.982 |
| bus | 682 | 8 | 0.705 / 0.742 | 0.829 / 0.859 | 0.852 / 0.877 |
| hospital | 569 | 8 | 0.644 / 0.656 | 0.795 / 0.833 | 0.829 / 0.857 |
| school | 4044 | 8 | 0.698 / 0.713 | 0.856 / 0.876 | 0.871 / 0.885 |

## Sensitivity (test macro-F1, mean over seeds)

| Subset | n windows | clips | Keypoint ST-GCN W32 | RGB MViTv2-S (heads blurred) | Late fusion w = 0.5 |
|---|---|---|---|---|---|
| all | 5463 | 200 | 0.704 | 0.853 | 0.870 |
| without_deliberate | 5160 | 198 | 0.703 | 0.853 | 0.871 |
| without_golden | 1219 | 99 | 0.634 | 0.848 | 0.871 |

## Four models on P2's balanced Qwen sample, test (400 windows, 50 per class)

| Model | Macro-F1 | Accuracy | 95 % CI (s0) |
|---|---|---|---|
| Keypoint ST-GCN W32 | 0.744 ± 0.024 | 0.744 | 0.705–0.792 |
| RGB MViTv2-S (heads blurred) | 0.849 | 0.848 | 0.811–0.883 |
| Late fusion w = 0.5 | 0.888 ± 0.004 | 0.888 | 0.860–0.923 |
| Qwen3-VL-4B zero-shot | 0.260 | 0.275 | 0.204–0.315 |

Paired (s0): Qwen − keypoint -0.493 (-0.558 to -0.429); Qwen − RGB -0.589 (-0.652 to -0.524); Qwen − fusion -0.633 (-0.693 to -0.572)
