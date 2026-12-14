# Quickstart: install, run and reproduce (Windows PowerShell)

Every command below was run on a clean clone on 2026-12-14 (Windows 11, Python 3.11, uv), except
those marked **needs data**: they need run folders that live on the team Drive, not in git.

## What this repository runs, and what it does not

| Runs here, on its own | Needs Team 1's tracks, external files or the official repository |
|---|---|
| Behaviour stage on any `tracks.jsonl`: rule-based ownership, the 7 event indicators, keypoint (ST-GCN) action evidence | A `tracks.jsonl` for real video: produced by Team 1's perception (detect, pose, blur heads, track) in the official repository. **This repository does not process raw video.** |
| Late fusion of keypoint and RGB scores, given a per-person RGB score file | The RGB score file itself: `behavior/actions/rgb_runtime.py` (P2's MViTv2-S on head-blurred crops, GPU) is in the official repository |
| ST-GCN training, val selection, window study, fusion-weight selection, test consolidation | MEVA videos and poses (`$DATA_ROOT`), P2's probability files, the run folders on Drive |
| Synthetic scenes with exact ownership truth, scoring | Learned ownership (P3's pair transformer), MViTv2-S training, golden-event evaluation (D5/D6), annotated/blurred video output: official repository |

Official integrated repository (primary course submission):
`https://github.com/Ahmad-Zeid/Privacy-Preserving-Intelligent-Video-Analytics` (private).

## 1. Clone

```powershell
git clone https://github.com/HananZ29/faceblind-va-team2.git
```
```powershell
cd faceblind-va-team2
```

## 2. Install (clean environment)

Needs Python ≥ 3.11 and [uv](https://docs.astral.sh/uv/) (`pip install uv`).

```powershell
uv sync --extra behavior
```

Exact versions: `uv.lock` (used by `uv sync`) or `requirements.txt` (`pip install -r requirements.txt`,
all extras). Add `--extra tracking` only for pose extraction on MEVA. Check the install:

```powershell
uv run python -m pytest -q
```

Expected: `233 passed, 4 skipped` (CPU, no downloads, about 2 minutes).

## 3. Model weights

The keypoint model (ST-GCN W32, seed 0) is `actions-keypoint-W32-s0.pt` in the release folder
`faceblind-va-release/models/`
(<https://drive.google.com/drive/folders/1VEpCwvwIcafncTj2NAKguGq_CuGjZ2_i>; access is granted by the
project team). Put it in `models\` and check it:

```powershell
New-Item -ItemType Directory -Force models
```
```powershell
(Get-FileHash models\actions-keypoint-W32-s0.pt -Algorithm SHA256).Hash
```

Expected: `4E99F121678DEFE58E875B9EF5C9223BEC1FA18DFD22C54F8E226AC8C77C1E06`. The three seeds used in
the report are `runs/study-v2/rtmpose-m-v2/W32-s{0,1,2}/best.pt` on the team Drive. RTMPose-m (pose
extraction only) downloads itself from the URL in `configs/input_contract.yaml`.

## 4–7. Run the behaviour stage

Synthetic scenes (no dataset needed) give a `tracks.jsonl` with keypoints:

```powershell
uv run python -m behavior.ownership.synthetic --n 3 --seed 0 --out-dir outputs/synthetic
```

**ST-GCN inference + ownership + events** (action probabilities go into each event's evidence; they
never trigger events):

```powershell
uv run python -m behavior.run outputs/synthetic/syn-0-00000/tracks.jsonl --out-dir outputs/pred --actions-model models/actions-keypoint-W32-s0.pt
```

**Late fusion** with RGB scores (weight 0.5, frozen on val in `configs/actions/p1_final.yaml`).
`RGB_SCORES.jsonl` has one line per person and window: `{"track_id": 3, "t": 12.4, "probs": {"pick_up": 0.1, ...}}`,
written by `rgb_runtime.py` in the official repository:

```powershell
uv run python -m behavior.run TRACKS.jsonl --out-dir outputs/fused --actions-model models/actions-keypoint-W32-s0.pt --rgb-scores RGB_SCORES.jsonl
```

**Zone indicators** need a zone file for the camera: add `--zones configs/zones/<camera>.yaml`.

**Structured results:** `outputs/pred/ownership.jsonl` and `outputs/pred/events.jsonl`, both checked by:

```powershell
uv run python -m contracts.validate events outputs/pred/events.jsonl
```
```powershell
uv run python -m contracts.validate ownership outputs/pred/ownership.jsonl
```

Annotated or blurred video is produced only by the official repository (`serving.pipeline.run`).

**Score** against truth (synthetic scenes have ownership truth, not event truth):

```powershell
uv run python -m evaluation.team2.score --true-events contracts/fixtures/events.sample.jsonl --pred-events outputs/pred/events.jsonl --true-ownership outputs/synthetic/syn-0-00000/true_ownership.jsonl --pred-ownership outputs/pred/ownership.jsonl
```

Expected: owner accuracy 0.9537, state accuracy 0.9523.

## 8. Minimal smoke test

```powershell
uv run python -m contracts.validate tracks contracts/fixtures/tracks.sample.jsonl
```
```powershell
uv run python -m behavior.run contracts/fixtures/tracks.sample.jsonl --out-dir outputs/fixture
```

Expected: `3 ownership frames, 0 events`.

## 9. Reproduce the main results

**Held-out test tables and figures** from the saved single test run (no GPU, seconds). **Needs data:**
copy from the team Drive `results/p1-independent/20261214-075550/`, `results/p1-val-compare/val_compare.json`
and `results/p1-final/p1_final_numbers.json` into `runs\`:

```powershell
uv run python -m evaluation.team2.p1_test_report --run runs/p1-independent/20261214-075550 --val-compare runs/val_compare.json --val-numbers runs/p1_final_numbers.json --out outputs/p1-test-report --figures outputs/p1-test-report/figures
```

Result: `outputs/p1-test-report/p1_test_numbers.json` identical to `docs/results/p1_test_numbers.json`
(checked on the clean clone).

**Validation comparison and fusion weight. Needs data:** the manifest, the three seed folders with
`val_probs.npz`, and P2's run folder:

```powershell
uv run python -m behavior.actions.val_compare --manifest DATA/manifests/meva_windows_v2.jsonl --study DATA/runs/study-v2/rtmpose-m-v2 --p2 mvitv2_s=DATA/runs/p2-rgb-actions-mariam --out outputs/val-compare --figures
```

**From scratch (GPU, hours). Needs data:** MEVA download and split (`data/scripts/`, P2), pose
extraction, then training per seed (see `docs/reproducibility.md`):

```powershell
uv run python -m behavior.actions.pose_extract DATA/manifests/meva_windows_v2.jsonl --data-root DATA --out-dir DATA/poses/rtmpose-m-v2
```
```powershell
uv run python -m behavior.actions.train --config configs/actions/stgcn_pose.yaml --pose-dir DATA/poses/rtmpose-m-v2 --out-dir runs/W32-s0 --seed 0
```

The single test scoring (`behavior.actions.final_eval`, Kaggle driver in `notebooks/team2/`) was run
once on 2026-12-14 and must not be rerun for selection. Its outputs are the source of every test number.

## Limitations to state when presenting

- The held-out test is P1's independent evaluation (decision 0010 in the course repository was
  Proposed when it ran).
- Golden-event results on Team 1's tracks are poor (rules 1 TP / 70 FP; transformer 0 TP / 170 FP).
- Keypoint accuracy is inflated by an annotation-timing shortcut (`docs/results/p1-final-results.md` §4).
- W&B: runs were logged offline; logs are kept on Drive and are not needed for any step above.
