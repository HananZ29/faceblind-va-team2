# evaluation/

| Folder | Content |
|---|---|
| `common/` | Shared utilities: temporal event matching (±2 s), so all numbers are computed the same way |
| `team2/` | Owner accuracy, state accuracy, time-to-correct-owner, event P/R/F1 (`python -m evaluation.team2.score`) |

Action-model metrics (macro-F1, per-class accuracy, confusion matrices) live with the models in
`behavior/actions/metrics.py`.

Evaluation code must be tested (`tests/`): a wrong metric silently corrupts the report.
