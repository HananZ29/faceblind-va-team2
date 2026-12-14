# Research figures (generated charts only)

The only images allowed in git ([decision 0012](../../decisions/0012-generated-research-figures.md)):
charts drawn by code in this repository from aggregate metrics. No frames, crops, video stills,
screenshots or photos, blurred or not. CI and `tests/test_figures_policy.py` enforce it: every
image here is a `.png` listed below, at most 500 KB, and carries matplotlib's `Software` stamp.

| File | Generator | Data (val only) | Shows |
|---|---|---|---|
| `p1_fig1_configurations.png` | `behavior/actions/study_report.py` `figures` | `runs/study-v2/rtmpose-m-v2/W*-s*/study_v2.json` | every configuration, annotated vs full windows, each seed and the mean |
| `p1_fig2_full_windows_per_class.png` | `behavior/actions/study_report.py` `figures` | same | W32 base per-class accuracy, annotated vs full windows (mean ± SD) |
| `p1_fig3_person_height.png` | `behavior/actions/study_report.py` `figures` | same | W32 base macro-F1 per person-height bin, with n |
| `p1_fig4_crop_tradeoff.png` | `behavior/actions/study_report.py` `figures` | same | crop − base per condition, paired by seed |

Added 2026-12-13 (val only; `docs/results/p1-val-comparison.md`):

| File | Generator | Data (val only) | Shows |
|---|---|---|---|
| `val_models_macro_f1.png` | `behavior/actions/val_compare.py` | `val_probs.npz` of W32-s{0,1,2} and P2's MViTv2-S | val macro-F1 of keypoint, RGB and out-of-fold fusion per seed, 95 % clip-bootstrap intervals |
| `val_models_per_class.png` | `behavior/actions/val_compare.py` | same | per-class val recall of the three models (mean of 3 seeds) |
| `val_models_by_height.png` | `behavior/actions/val_compare.py` | same | val macro-F1 per person-height bin, keypoint vs RGB |

SHA-256: val_models_macro_f1.png 808e236513062c1d18516c80b2c9e8ae2f873b078caa978f76e5a28c12dedd30;
val_models_per_class.png d263fcc87835007c2189487a436c0b4968758b40a9344ff03401b123eec998e8;
val_models_by_height.png 95a79d432914f4ef452147f6cfd532525cc748c7dd05ac6e335121a9fe6cbb06.
The two real-data figures of `p1-real-data-validation.md` (`detector_box_shift.png`,
`team1_person_recall_by_height.png`) are drawn by code this repository does not carry
(`evaluation/team2/track_shift.py` in the course repository), so they are kept there and on Drive.

Added 2026-12-13 (final report `docs/results/p1-final-results.md`; numbers in `p1_final_numbers.json`):

| File | Generator | Data | Shows |
|---|---|---|---|
| `p1_val_confusion_matrices.png` | `evaluation/team2/p1_final_figures.py` | val `val_probs.npz` of W32-s{0,1,2} and P2's MViTv2-S | row-normalised confusion matrices: keypoint (mean of 3 seeds), RGB, fusion w = 0.5 |
| `p1_fusion_weight_sensitivity.png` | `evaluation/team2/p1_final_figures.py` | same | val macro-F1 vs fusion weight per seed, RGB alone, frozen 0.5 |
| `p1_golden_d5.png` | `evaluation/team2/p1_final_figures.py` | golden event clips (held out): `golden_eval.json`, `gt_object_coverage.json` of the course repository's run b4f53fe | object coverage of each labelled event in MEVA's boxes; D5 TP/FP per type |
| `p1_throughput.png` | `evaluation/team2/p1_final_figures.py` | `throughput.json` (G331 val clip, laptop CPU, 4 torch threads) | Team 2 stage speed vs real time |
| `p1_system_architecture.png` | `evaluation/team2/p1_final_figures.py` | none (diagram) | the integrated pipeline |

SHA-256: p1_val_confusion_matrices.png b1f677e5905964f56ef2cca70a0e13fd932363b68ef57e34c318e2e0795e44c3;
p1_fusion_weight_sensitivity.png 791cf44252dbf30e7d532acff1ee8cc9de119e40724e571ed9b75846f3cb1297;
p1_golden_d5.png f0d3be32818f437a90c94871c65e18de13232638cd9c2cb69feee682e2ccc088;
p1_throughput.png d6c3d9a6317214ee765c5c1776c14476b1c83b5905c627ab8fbc41a31f3b4853;
p1_system_architecture.png 8e7b186f243e5f900cc454594dc9ec50681f42c98470b7a94a3223cf7e622b58.

Added 2026-12-14 (held-out test, scored once; `docs/results/p1-final-results.md` §4b; numbers in
`docs/results/p1_test_numbers.json`, tables in `docs/results/p1_test_tables.md`):

| File | Generator | Data | Shows |
|---|---|---|---|
| `p1_test_vs_val_models.png` | `evaluation/team2/p1_test_report.py` | run `20261214-075550` (`final.json`, `test_compare.json`) + val comparison | val mean and test macro-F1 per seed, 95 % clip-bootstrap intervals |
| `p1_test_paired_differences.png` | `evaluation/team2/p1_test_report.py` | same | paired differences (RGB − keypoint, fusion − RGB, fusion − keypoint), val vs test, per seed |
| `p1_test_by_height.png` | `evaluation/team2/p1_test_report.py` | same | test macro-F1 per person-height bin, three models |

SHA-256: p1_test_vs_val_models.png 81fb34e9892ce2cef2406d16c89e091642c085f6a7db62bb08b805dc682b4b2b;
p1_test_paired_differences.png ce64132537ef43370041e9c9d72d7c989794ba025dd204b396b94b4bda388c12;
p1_test_by_height.png ef70331e968a7220e1470c5aec7812c275fe109e2401e5e2f021607e41b1050c.

Regenerate (seconds, CPU) from a local copy of the study's run folders on Drive:

```bash
uv run --extra behavior python -c "from behavior.actions.study_report import figures; figures('<study copy>', 'docs/results/figures')"
```

Copies: personal Drive `results/p1-figures/`.
