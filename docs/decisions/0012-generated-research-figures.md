# 0012 — Generated research figures in git (docs/results/figures/ only)

- **Status:** Proposed — needs @mms161 and @Tia-Charaf
- **Date:** 2026-12-12
- **Deciders:** @HananZ29 (proposer), @mms161, @Tia-Charaf
- **Affects:** repository rules (`AGENTS.md` rule 2, decision 0003), CI
- **Amends:** 0003 (narrowly; 0003 otherwise unchanged)

## Context
Decision 0003 keeps pipeline outputs out of git, and CI blocks every image file. The report,
poster and presentation need the P1 result charts, which are drawn by code from aggregate val
metrics (no person, frame or footage in them) and must stay next to the results text they explain.

## Decision
Charts may be committed under `docs/results/figures/` only, when all of these hold (CI enforces
them in `tests/test_figures_policy.py` and the "Block media" step):
1. a lowercase `.png` directly in that folder, at most 500 KB;
2. drawn by matplotlib from aggregate metrics (the PNG's `Software` stamp), by a generator in this
   repository, listed with its data source in `docs/results/figures/README.md`;
3. never a frame, crop, still, screenshot or photo of footage, blurred or not.

Everything else stays as it was: no videos, frames, crops, datasets, weights or other outputs;
every other image path and type is still blocked; the 2 MB file limit is unchanged.

## Consequences
- Easier: the figures live with the results docs and are reviewed in the PR that changes them.
- Harder: each new figure needs a README row; a chart made outside matplotlib does not pass.
- Review still matters: a matplotlib-rendered image of footage would pass the checks, so the
  reviewer of any PR touching `docs/results/figures/` checks that it is a chart.
