# Face-Blind Video Analytics — Team 2: Behavioral AI & Pattern Recognition (Airbus × AUB Advanced ML)

Team 2's part of a proof-of-concept video analytics pipeline that links each object to its owner,
recognises person actions, and flags events such as an abandoned object, a handoff, or
restricted-zone entry — **without facial recognition**. Team 2's models see only face-blind
tracks: boxes, 17 body keypoints per person, or person crops whose heads are blurred.

Built for the AUB Advanced Machine Learning course (CMPS 364, Fall 2026), an industry project with
Airbus. This repository keeps the joint repository's layout, rules, shared contracts and git
history; Team 1's `perception/` and `serving/` stay in the joint repository.

| Member | Role | Main code |
|---|---|---|
| @HananZ29 | P1 — keypoint-only action model (RTMPose + ST-GCN), MEVA data audit, person-size analysis, late fusion, event engine | `behavior/actions/`, `behavior/events/`, `behavior/run.py` |
| @mms161 | P2 — MEVA action split, manifest and video download, RGB action model (MViTv2-S), VLM baseline | `data/scripts/`, `data/splits/`, `behavior/actions/clip_loader.py` |
| @Tia-Charaf | P3 — ownership (pair features, rules baseline, synthetic scenes), Team 2 scoring | `behavior/ownership/`, `evaluation/team2/`, `evaluation/common/` |

## How it fits together

```
Team 1 (joint repository)            Team 2 (this repository)
video ─► detect → blur heads ─► tracks.jsonl ─┬─► behavior/ownership/  ─► ownership.jsonl
         → pose → track + re-ID               ├─► behavior/actions/    ─► action probabilities
                                              └─► behavior/events/     ─► events.jsonl
                                                  (configs/indicators.yaml, configs/zones/)
evaluation/team2/: event P/R/F1 (±2 s), owner and state accuracy, time to correct owner
```

The interface is three JSON Lines files defined in [`contracts/`](contracts) (`tracks`,
`ownership`, `events`). Action models are trained on [MEVA](https://mevadata.org) ground-truth
activity tracks: 8 classes, split v1 (`data/splits/`, 32,903 windows; train/val/test
22,319 / 5,120 / 5,464).

| Part | Code | Config |
|---|---|---|
| Split, manifest, MEVA download (P2) | `data/scripts/{make_split,build_manifest,download_meva}.py` | `data/splits/` |
| Pose extraction, RTMPose-m (P1) | `behavior/actions/pose_extract.py` | `configs/actions/pose_extraction.yaml` |
| ST-GCN training and val selection (P1) | `behavior/actions/{dataset,windows,stgcn,train,metrics}.py` | `configs/actions/stgcn_pose.yaml` |
| Window-length study, shortcut probe (P1) | `behavior/actions/window_study.py` | `configs/actions/window_study.yaml` |
| Actions on tracks, late fusion (P1) | `behavior/actions/{predict,fusion}.py` | |
| RGB clip loading (P2) | `behavior/actions/clip_loader.py` | |
| Ownership (P3) | `behavior/ownership/{features,rules,synthetic}.py` | `configs/ownership/` |
| Event engine, 7 indicators (P1) | `behavior/events/`, `behavior/run.py` | `configs/indicators.yaml`, `configs/zones/` |
| Scoring (P3) | `evaluation/team2/`, `evaluation/common/event_matching.py` | |

## Start here

1. Read [AGENTS.md](AGENTS.md) — project context and rules (as in the joint repository).
2. Read [CONTRIBUTING.md](CONTRIBUTING.md) — branches, PRs, Colab, experiments.
3. Set up:

```bash
git clone https://github.com/HananZ29/faceblind-va-team2.git
cd faceblind-va-team2
make setup                                  # needs uv: https://docs.astral.sh/uv/
uv sync --extra behavior --extra tracking   # torch, OpenCV, rtmlib, transformers, wandb
make check                                  # ruff + pytest, CPU only, no downloads
```

4. Run the full Team 2 pipeline without any dataset, on P3's synthetic scenes (exact ownership
   truth, no pixels):

```bash
uv run python -m behavior.ownership.synthetic --n 3 --seed 0 --out-dir outputs/synthetic
uv run python -m behavior.run outputs/synthetic/syn-0-00000/tracks.jsonl --out-dir outputs/pred
uv run python -m evaluation.team2.score \
    --true-events contracts/fixtures/events.sample.jsonl --pred-events outputs/pred/events.jsonl \
    --true-ownership outputs/synthetic/syn-0-00000/true_ownership.jsonl \
    --pred-ownership outputs/pred/ownership.jsonl
```

Only the ownership scores are meaningful there (synthetic scenes have no event truth). Training on
MEVA: [docs/reproducibility.md](docs/reproducibility.md). The P1 notebooks are in
[`notebooks/team2/`](notebooks/team2).

## Docs

- [Project scope](docs/project-scope.md) · [Team split and rationale](docs/team-split-plan.md) ·
  [Decision log](docs/decisions/README.md)
- Results and methods: [P1 design](docs/results/p1-design-keypoint-action-model.md) ·
  [P1.0 MEVA data](docs/results/p1.0-meva-action-data.md) · [P1 traceability](docs/results/p1-traceability.md)
- [Reproducibility](docs/reproducibility.md) · [Moving branches from the joint repository](docs/branch-transfer.md)

## Data and credits

No data, model weights or outputs are stored in this repository. We use [MEVA](https://mevadata.org)
(CC BY 4.0). The history keeps every original author, including Team 1 members' commits to shared
files (contracts, configs, split ID lists, CI, docs).
