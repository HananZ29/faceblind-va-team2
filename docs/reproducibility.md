# Reproducing our results

Models, windows and thresholds are selected on **val**; test is scored once, at the end
(`--eval-test`). Golden clips (`data/splits/golden_clips.txt`) are never used for training or tuning.

## External inputs (not in git)

| Input | Source | Path under `DATA_ROOT` |
|---|---|---|
| MEVA videos | public bucket `s3://mevadata-public-01/drops-123-r13` (anonymous, AWS CLI `--no-sign-request`) | `meva/` (or streamed by `pose_extract --fetch`) |
| MEVA annotations | `https://gitlab.kitware.com/meva/meva-data-repo`, commit `421841a7` (split v1 verified against it) | `meva-data-repo/` |
| Window manifest | `python data/scripts/build_manifest.py --data-root $DATA_ROOT` | `manifests/meva_windows_v1.jsonl` |
| RTMPose-m weights | downloaded by rtmlib from the URL in `configs/input_contract.yaml` | rtmlib cache |
| W&B (optional) | `WANDB_API_KEY` in Colab Secrets or `.env` (see `.env.example`); notebooks log offline to Drive by default | `wandb/` |
| Tracks of real video (end to end only) | any perception system that writes `tracks.jsonl` ([contracts/README.md](../contracts/README.md)) | any path |

`DATA_ROOT` is any folder; on Colab the notebooks use `/content/drive/MyDrive/faceblind-va/data`.

## P1 pipeline (notebooks in `notebooks/team2/`, logic in `behavior/actions/`)

| Step | How | Output |
|---|---|---|
| Data audit | `hz-meva-exploration.ipynb` | `results/p1.0/` |
| Pose pilot (200 windows) | `hz-pose-pilot.ipynb` | `results/p1.1-pilot/` |
| Pose extraction, train + val (CPU, resumable) | `hz-p1-driver.ipynb` with `SEQUENCE = "extract"`, or `python -m behavior.actions.pose_extract MANIFEST --fetch` | `poses/rtmpose-m-v1/` (27,439 windows) |
| Window study 8/16/32 (val, GPU) | driver `SEQUENCE = "compare"` → `hz-window-study.ipynb` | `runs/window-study*/` |
| Thinning pre-flight checks (val, no training) | driver `SEQUENCE = "thinning-checks"` → `hz-thinning-checks.ipynb` | `runs/window-study-r2/rtmpose-m-v1/thinning_checks.json` |
| Temporal-thinning study, seeds 0–2 (val, GPU; after the checks) | driver `SEQUENCE = "thinning"` → `hz-thinning-study.ipynb` | `runs/window-study-r2/rtmpose-m-v1/` (`study_v2.json`, `thinning_*`) |
| ST-GCN run | `hz-stgcn-train.ipynb`, or `python -m behavior.actions.train --config configs/actions/stgcn_pose.yaml --pose-dir … --out-dir … --seed S` | `best.pt`, `metrics.json`, `val_probs.npz` |
| Fusion with P2 | `python -m behavior.actions.fusion --a P1_RUN --b P2_RUN --out DIR` | fused val scores, weight |

Every run records git commit, config, seed and a data fingerprint, and resumes from `last.pt`.

## Ownership and events

`python -m behavior.run TRACKS --out-dir OUT [--zones configs/zones/<camera>.yaml] [--actions-model best.pt]`,
scored with `python -m evaluation.team2.score` (see the README for a synthetic-data example).

## Not reproducible from this repository alone

- End-to-end ownership/event scores on real video need a perception system's `tracks.jsonl`.
- Golden-set ground truth is on the shared Drive; only the clip lists are in git.
- Work still on members' branches in the original course repository (e.g. P2's MViTv2-S training)
  arrives through [branch-transfer.md](branch-transfer.md) PRs.
