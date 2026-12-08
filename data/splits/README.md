# Split ID lists

One text/CSV file per list, IDs only. No media.

| File | What |
|---|---|
| `train.csv`, `val.csv`, `test.csv` | MEVA action split v1 (P2, `data/scripts/make_split.py`): one row per activity window (`window_id, clip_id, act_id, actor_id, start_frame, end_frame, label`), 22,319 / 5,120 / 5,464 windows. Split by recording date and hour, so cameras filming the same moment stay in one split |
| `golden_clips.txt` | Held-out MEVA clips (101), never used for training or tuning. P1.0 checks that no split overlaps them |
| `golden_events.csv` | Two MEVA clips with hand-picked bag events (abandoned, unattended), for event scoring only |
| `v2/train.csv`, `v2/val.csv`, `v2/test.csv` | **Proposed by P1 (2026-12-08), awaiting P2's review.** Split v1 with `actor_id` set to the activity's first `person` actor (v1 kept `actors[0]`, often the object); 2 rows with no person dropped; everything else identical. Rebuild and check: `python -m behavior.actions.split_v2 --ann-dir <KPF dir>` (`docs/results/p1-audit-2026-12-08.md`) |

**Provenance.** The golden lists were drawn in the original course repository (seeded sample,
stratified by site) as the shared held-out test set of the whole Airbus project, and are copied
here unchanged with their commit history so our results stay comparable with it.
