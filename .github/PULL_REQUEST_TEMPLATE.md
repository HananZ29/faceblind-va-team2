## What and why

Closes #

## Area
- [ ] Actions / events (`behavior/actions/`, `behavior/events/`) — P1
- [ ] Data, RGB model (`data/`, `clip_loader.py`) — P2
- [ ] Ownership, scoring (`behavior/ownership/`, `evaluation/`) — P3
- [ ] Shared (`contracts/`, `configs/`, `AGENTS.md`, root) → **get a look from the whole team**

## How I checked it
<!-- Tests added/updated, `make check` output, W&B run link for experiments, sample output validated with `python -m contracts.validate`. -->

## Checklist
- [ ] `make check` passes locally
- [ ] I read the whole diff myself
- [ ] No data, frames, video, weights, outputs, or secrets committed
- [ ] No forbidden models/datasets (Ultralytics, VideoMAE weights, RF-DETR XL/2XL, Market/MSMT/Duke); any new model/dataset has its license stated below
- [ ] Thresholds, paths and hyperparameters are in config, not code
- [ ] Contracts untouched — or a contract-change issue exists and the whole team approves
- [ ] If this changes a rule or a decision: `AGENTS.md` / `docs/decisions/` updated in this PR
- [ ] New learnings the team needs are added to the relevant `AGENTS.md`

## Licenses of new dependencies / models (if any)
