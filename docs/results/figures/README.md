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

Regenerate (seconds, CPU) from a local copy of the study's run folders on Drive:

```bash
uv run --extra behavior python -c "from behavior.actions.study_report import figures; figures('<study copy>', 'docs/results/figures')"
```

Copies: personal Drive `results/p1-figures/`.
