# Split ID lists

One text/CSV file per list, IDs only. No media.

| File | What |
|---|---|
| `train.csv`, `val.csv`, `test.csv` | MEVA action split **v2** (P2, `data/scripts/make_split.py`, commit df71769): one row per activity window; the actor is the activity's first `person` track. Same windows, spans, labels and split membership as v1 (commit a0efef8), which kept `actors[0]` (often the object). 2 rows whose activity lists no person stay in the CSVs and are skipped by `build_manifest.py`. Checked independently by `python -m behavior.actions.split_v2 --ann-dir <KPF dir>` |
| `golden_clips.txt` | Held-out MEVA clips (101), never used for training or tuning. P1.0 checks that no split overlaps them |
| `golden_events.csv` | Two MEVA clips with hand-picked bag events (abandoned, unattended), for event scoring only |

**Provenance.** The golden lists were drawn in the original course repository (seeded sample,
stratified by site) as the shared held-out test set of the whole Airbus project, and are copied
here unchanged with their commit history so our results stay comparable with it.
