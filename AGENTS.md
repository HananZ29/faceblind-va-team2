# AGENTS.md — project context and rules

Read this whole file before you change anything. It is short on purpose: details live in the files
it links to.

## 1. The project in five lines

- A **face-blind behavioral analytics framework**: from tracks of people and objects, it recognises
  person actions, links each object to its owner, and flags events (unattended/abandoned object,
  handoff, taken by non-owner, object left in zone, restricted-zone entry, loitering).
- Input: `tracks.jsonl` from any perception system (boxes, 17 body keypoints, track IDs; heads
  blurred upstream). Output: an **ownership timeline** and an **event list**.
- **No facial recognition, ever.** The models see only boxes, keypoints, or head-blurred crops.
- Team 2 project for AUB CMPS 364 (Advanced Machine Learning, Fall 2026), an industry project with
  Airbus. Deadline **Wed Dec 16, 2026**.
- The perception system is an external input provider; the format it must write is in
  [contracts/README.md](contracts/README.md).

## 2. Team and roles

| Member | Role | Main code |
|---|---|---|
| `@HananZ29` | P1: keypoint action model (RTMPose + ST-GCN), MEVA data audit, late fusion, event engine | `behavior/actions/`, `behavior/events/`, `behavior/run.py` |
| `@mms161` | P2: MEVA split, manifest and download, RGB action model (MViTv2-S), VLM baseline | `data/`, `behavior/actions/clip_loader.py` |
| `@Tia-Charaf` | P3: ownership (pair features, rules, synthetic scenes), scoring | `behavior/ownership/`, `evaluation/` |

```
tracks.jsonl ─┬─► behavior/ownership/  ─► ownership.jsonl
(input)       ├─► behavior/actions/    ─► action probabilities
              └─► behavior/events/     ─► events.jsonl   (thresholds: configs/indicators.yaml, zones: configs/zones/)
evaluation/team2/: event P/R/F1 (±2 s), owner and state accuracy, time to correct owner
```

## 3. Repo map

| Path | What |
|---|---|
| `contracts/` | Pydantic schemas, validator and sample fixtures for `tracks` (input), `ownership`, `events` |
| `configs/` | `input_contract.yaml` (what the input must look like), `indicators.yaml` (all event thresholds), `zones/<camera>.yaml`, model configs |
| `behavior/` | `actions/` `ownership/` `events/`, and `run.py` (tracks → ownership + events) |
| `evaluation/` | `common/` (event matching), `team2/` (scoring) |
| `notebooks/team2/` | Thin Colab drivers |
| `data/` | Split ID lists and download/manifest **scripts only**. Never data |
| `docs/` | Decisions, results and methods, reproducibility |
| `tests/` | pytest, CPU-only, no downloads |

## 4. Hard rules (CI, reviewers and agents all enforce these)

1. **Privacy.** No face detection *features*, face embeddings, emotion, "nervousness", demographic or
   appearance-based indicators. Track IDs are scoped to one video and never linked across videos.
   Images of people are head-blurred before display and never committed or logged.
2. **No data in git.** No videos, frames, crops, datasets, model weights, or pipeline outputs.
   Only exception: generated charts in `docs/results/figures/` ([decision 0012](docs/decisions/0012-generated-research-figures.md)).
3. **Licenses.** Do not use or `pip install` **Ultralytics YOLO** (AGPL) or **VideoMAE weights**
   (CC BY-NC). Allowed: rtmlib/RTMPose, MViTv2-S (torchvision), Qwen3-VL, MEVA (CC BY 4.0).
   Anything new: check the license and note it in the PR ([decision 0004](docs/decisions/0004-model-and-dataset-licenses.md)).
4. **Contracts are the interface.** `behavior/` reads only `tracks.jsonl` (plus head-blurred clips
   for the RGB model) and never imports a perception package. Never edit `contracts/` unless a
   contract change was agreed (process: `contracts/README.md`).
5. **Configs, not constants.** Thresholds, zones, class lists, paths and hyperparameters go in YAML
   under `configs/`, not in code.
6. **Reproducible runs.** Every training/eval run logs git commit, config, data version, seed and
   metrics (W&B project `faceblind-va`). Results without a commit hash don't go in the report.
7. **Held-out data stays held out.** Models, windows and thresholds are chosen on val; test is
   scored once at the end. Golden clips (`data/splits/golden_clips.txt`) are never used for
   training or tuning.
8. **Logic in modules, not notebooks.** Notebooks only install the repo, set paths, and call functions.

## 5. How work flows

- `main` should always work. Changes reach it through PRs from short-lived branches named
  `<name>/<topic>` (e.g. `hanan/window-study`).
- Branch → PR → CI green → a teammate reviews (CODEOWNERS suggests who) → merge.
- PRs stay small (aim < 400 changed lines, excluding generated files). One concern per PR.
- Details, Colab workflow and experiment conventions: [CONTRIBUTING.md](CONTRIBUTING.md).

## 6. Commands

```bash
make setup                                  # uv sync + pre-commit hooks (once)
uv sync --extra behavior --extra tracking   # torch, OpenCV, rtmlib, transformers, wandb
make check                                  # ruff + pytest — run before every PR (CI runs the same)
make format                                 # auto-fix lint and formatting
uv run python -m contracts.validate tracks path/to/tracks.jsonl
```

## 7. Decisions and status — where things live

- **Decisions** → `docs/decisions/NNNN-short-title.md`, never edited after acceptance (write a new
  one that supersedes it). Index: [docs/decisions/README.md](docs/decisions/README.md).
- **Tasks and status** → GitHub Issues.
- **Experiment results** → W&B; summaries for the report → `docs/results/`.
- **Personal notes / local paths** → `AGENTS.local.md` (gitignored).

## 8. Conventions for contributors and coding tools

- Before coding: read this file, `behavior/AGENTS.md` if you work there, and any decision record
  the task touches. If the task conflicts with a rule here, stop and ask.
- Make the smallest change that does the task. New dependency → the right extra in `pyproject.toml`.
- Write or update tests for anything in `contracts/`, `evaluation/`, event rules and data
  transforms. Tests run on CPU in seconds with no downloads (`contracts/fixtures/` or synthetic data).
- Run `make check` before saying you're done. Report honestly if anything fails.
- Never commit secrets, data, weights, or notebook outputs. Never push to `main` directly.
- Commit messages: imperative, prefixed with scope — `behavior: GRU ownership baseline`,
  `contracts: add optional track.velocity`.
