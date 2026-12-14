# Face-Blind Behavioral Analytics

A framework that recognises person actions, links each object to its owner, and flags events such
as an abandoned object, a handoff, or restricted-zone entry — **without facial recognition**. It
works on face-blind tracks only: boxes, 17 body keypoints per person, and track IDs, with heads
blurred upstream.

Team 2 project for AUB CMPS 364 (Advanced Machine Learning, Fall 2026), an industry project with
Airbus.

| Member | Role | Main code |
|---|---|---|
| @HananZ29 | P1 — keypoint-only action model (RTMPose + ST-GCN), MEVA data audit, person-size analysis, late fusion, event engine | `behavior/actions/`, `behavior/events/`, `behavior/run.py` |
| @mms161 | P2 — MEVA action split, manifest and video download, RGB action model (MViTv2-S), VLM baseline | `data/scripts/`, `data/splits/`, `behavior/actions/clip_loader.py` |
| @Tia-Charaf | P3 — ownership (pair features, rules baseline, synthetic scenes), scoring | `behavior/ownership/`, `evaluation/team2/`, `evaluation/common/` |

## How it fits together

```
any perception system                         this framework
(detect → pose → blur heads → track)
        │
        └─► tracks.jsonl ─┬─► behavior/ownership/  ─► ownership.jsonl
            (input)       ├─► behavior/actions/    ─► action probabilities
                          └─► behavior/events/     ─► events.jsonl
                              (configs/indicators.yaml, configs/zones/)
evaluation/team2/: event P/R/F1 (±2 s), owner and state accuracy, time to correct owner
```

The framework reads one input file, `tracks.jsonl`. Its format, the settings a provider should
match (10 fps, RTMPose-m COCO-17 keypoints) and how to plug in a perception system are in
[`contracts/README.md`](contracts/README.md) and [`configs/input_contract.yaml`](configs/input_contract.yaml).
Action models are trained on [MEVA](https://mevadata.org) ground-truth activity tracks: 8 classes,
split v2 (`data/splits/`, by recording date and hour; train/val/test 22,319 / 5,120 / 5,463 windows
in manifest v2, SHA-256 `69ff8212…`), with keypoints extracted by our own pose pipeline.

| Part | Code | Config |
|---|---|---|
| Split, manifest, MEVA download (P2) | `data/scripts/{make_split,build_manifest,download_meva}.py` | `data/splits/` |
| Pose extraction, RTMPose-m (P1) | `behavior/actions/pose_extract.py` | `configs/actions/pose_extraction.yaml`, `configs/input_contract.yaml` |
| ST-GCN training and val selection (P1) | `behavior/actions/{dataset,windows,stgcn,train,metrics}.py` | `configs/actions/stgcn_pose.yaml` |
| Window-length study, shortcut probe (P1) | `behavior/actions/window_study.py` | `configs/actions/window_study.yaml` |
| Temporal thinning against the fill-pattern shortcut (P1) | `behavior/actions/thinning.py` | `configs/actions/thinning_study.yaml` |
| Actions on tracks, late fusion (P1) | `behavior/actions/{predict,fusion}.py` | |
| RGB clip loading (P2) | `behavior/actions/clip_loader.py` | |
| Ownership (P3) | `behavior/ownership/{features,rules,synthetic}.py` | `configs/ownership/` |
| Event engine, 7 indicators (P1) | `behavior/events/`, `behavior/run.py` | `configs/indicators.yaml`, `configs/zones/` |
| Scoring (P3) | `evaluation/team2/`, `evaluation/common/event_matching.py` | |
| Input/output formats | `contracts/` (schemas, validator, fixtures) | |

## Main results (P1)

Every number comes from a file in [`docs/results/`](docs/results) with its commit
([`p1-final-results.md`](docs/results/p1-final-results.md), tables in
[`p1_test_tables.md`](docs/results/p1_test_tables.md)).

| MEVA, 8 classes, macro-F1 | Validation (5,120 windows) | Held-out test (5,463, scored once) |
|---|---|---|
| Keypoint ST-GCN, no pixels (P1; 3 seeds) | 0.724 ± 0.003 | 0.704 ± 0.009 |
| MViTv2-S, heads blurred (P2) | 0.840 | 0.853 |
| Late fusion, weight 0.5 frozen on val (P1) | 0.857 ± 0.001 | 0.870 ± 0.004 |
| Qwen3-VL-4B zero-shot (P2; balanced 400-window subset) | 0.264 | 0.260 |
| Golden events on Team 1's tracks (8 clips, 11 labels): rules / learned ownership | – | 1 TP, 70 FP / 0 TP, 170 FP |

The test split was scored once, as P1's independent evaluation while the course repository's decision
0010 was still Proposed ([`p1-independent-evaluation.md`](docs/results/p1-independent-evaluation.md)).
Limitations (annotation-timing shortcut, one RGB run, 11 event labels) are in `p1-final-results.md` §7.

**Install, run and reproduce: [QUICKSTART.md](QUICKSTART.md)** (tested PowerShell commands).

## What is in this repository, and what is not

This repository holds the behaviour stage and P1's research code. It reads `tracks.jsonl`; it does not
process raw video. The following live only in the official integrated course repository
([Ahmad-Zeid/Privacy-Preserving-Intelligent-Video-Analytics](https://github.com/Ahmad-Zeid/Privacy-Preserving-Intelligent-Video-Analytics),
private): Team 1's perception (detection, pose on video, head blur, tracking, re-ID) and video output;
the per-person RGB runner `rgb_runtime.py` and P2's MViTv2-S training; P3's learned ownership models;
the golden-event evaluation (D5/D6) and the test-time comparison scripts. Here, ownership is the rules
baseline, and RGB scores are fused when supplied as a file.

## Start here

1. Read [AGENTS.md](AGENTS.md) — project context and rules.
2. Read [CONTRIBUTING.md](CONTRIBUTING.md) — branches, PRs, Colab, experiments.
3. Set up:

```bash
git clone https://github.com/HananZ29/faceblind-va-team2.git
cd faceblind-va-team2
make setup                                  # needs uv: https://docs.astral.sh/uv/
uv sync --extra behavior --extra tracking   # torch, OpenCV, rtmlib, transformers, wandb
make check                                  # ruff + pytest, CPU only, no downloads
```

4. Run the whole framework without any dataset or perception system, on P3's synthetic scenes
   (exact ownership truth, no pixels):

```bash
uv run python -m behavior.ownership.synthetic --n 3 --seed 0 --out-dir outputs/synthetic
uv run python -m contracts.validate tracks outputs/synthetic/syn-0-00000/tracks.jsonl
uv run python -m behavior.run outputs/synthetic/syn-0-00000/tracks.jsonl --out-dir outputs/pred
uv run python -m evaluation.team2.score \
    --true-events contracts/fixtures/events.sample.jsonl --pred-events outputs/pred/events.jsonl \
    --true-ownership outputs/synthetic/syn-0-00000/true_ownership.jsonl \
    --pred-ownership outputs/pred/ownership.jsonl
```

Only the ownership scores are meaningful there (synthetic scenes have no event truth). The same
`behavior.run` command takes a `tracks.jsonl` from any perception system. Training on MEVA:
[docs/reproducibility.md](docs/reproducibility.md). The P1 notebooks are in
[`notebooks/team2/`](notebooks/team2).

## Docs

- [Input format and how to plug in a perception system](contracts/README.md) ·
  [Decision log](docs/decisions/README.md)
- Results and methods: [P1 design](docs/results/p1-design-keypoint-action-model.md) ·
  [P1.0 MEVA data](docs/results/p1.0-meva-action-data.md) · [P1 traceability](docs/results/p1-traceability.md)
- [Reproducibility](docs/reproducibility.md) · [Moving branches from the original course repository](docs/branch-transfer.md)

## Data, provenance and credits

No data, model weights or outputs are stored in this repository. Datasets and models:
[MEVA](https://mevadata.org) (CC BY 4.0), RTMPose-m through rtmlib (Apache 2.0), ST-GCN
(Yan et al., AAAI 2018; re-implemented here, trained from scratch); P2's MViTv2-S (torchvision,
Kinetics-400 weights, BSD-3) and Qwen3-VL (Apache 2.0) are used only through their saved predictions.
Model weights: [QUICKSTART.md §3](QUICKSTART.md). Exact package versions: `uv.lock`, `requirements.txt`.

**Use of generative AI.** P1's code, analyses and documentation were written with Claude Code
(Anthropic) as a coding assistant under P1's direction; P1 set the research questions, data and
held-out protocol, ran the experiments and reviewed every change. Every reported number is computed by
committed code from saved predictions or run outputs.

This repository was split out of the joint Airbus course repository, where our work was developed
next to another team's perception pipeline ([decision 0010](docs/decisions/0010-standalone-behavioral-framework.md)).
That pipeline is not part of this repository; it is one possible provider of `tracks.jsonl`. The
commit history of every file kept here is preserved with its original authors, including members
of the other team who wrote shared files: the repository setup and CI, the contracts
(`contracts/`), configuration files, and the golden clip lists in `data/splits/`.
