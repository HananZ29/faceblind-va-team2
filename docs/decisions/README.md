# Decision log

One file per decision, numbered. A decision record is short: context, decision, consequences.
Once **Accepted** it is not edited; to change it, write a new record that says `Supersedes: NNNN` and
mark the old one `Superseded by: MMMM`. If a decision changes a rule in `AGENTS.md`, update `AGENTS.md`
in the same PR.

To add one: copy `0000-template.md` to the next number and open a PR with the `decision` label.
Anything touching contracts, configs, data or workflow needs agreement from the whole team.

Records 0003–0009 were written in the original course repository and are kept unchanged, as
written there (they mention the other team, whose records are not part of this repository; the
numbering gaps are those records).

| # | Decision | Status |
|---|---|---|
| [0003](0003-data-and-experiment-storage.md) | No data/weights in git; Drive for data, W&B for runs and weights | Accepted |
| [0004](0004-model-and-dataset-licenses.md) | Allowed and forbidden models/datasets (licenses) | Accepted |
| [0005](0005-contracts-v0-1-and-layout.md) | Contracts draft v0.1; `evaluation/` instead of `eval/` | Proposed |
| [0009](0009-split-id-lists-size-limit.md) | One 2 MB file limit (pre-commit and CI) so split ID lists fit; amends 0003's 1 MB | Proposed |
| [0010](0010-standalone-behavioral-framework.md) | Standalone behavioral analytics repository; perception is an external input provider | Proposed |
| [0011](0011-team2-action-test-eligibility.md) | Team 2 action models scored once on the full test split (golden clips included) after freezing on val; reported with and without the hand-picked clips | Proposed — approved by @HananZ29; pending @mms161, @Tia-Charaf, @nour-sakr, Team 1 |
| [0012](0012-generated-research-figures.md) | Generated research charts allowed in git under `docs/results/figures/` only (listed, ≤ 500 KB, matplotlib-drawn); all other media still blocked | Proposed — needs @mms161, @Tia-Charaf |
| [0013](0013-expedited-acceptance-of-0011.md) | 0011 Accepted with one approval per team (@HananZ29, @mms161, @nour-sakr); others informed and may object; test gate unchanged | Proposed — approved by @HananZ29 |
