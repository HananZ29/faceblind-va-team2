# data/ — scripts and ID lists, never data

This folder holds **scripts and ID lists**, never media, datasets, labels or weights
([decision 0003](../docs/decisions/0003-data-and-experiment-storage.md)).

| Path | Content |
|---|---|
| `scripts/` | MEVA split, window manifest and video download (P2): `make_split.py`, `build_manifest.py`, `download_meva.py` |
| `splits/` | Train/val/test **ID lists** and the held-out golden clip lists. Changing a split needs a decision record |

Where the data lives: a shared private Google Drive folder `faceblind-va/data/`, mounted at
`$DATA_ROOT` (on Colab: `/content/drive/MyDrive/faceblind-va/data`). The folders this repository
reads and writes:

```
$DATA_ROOT/
├── meva/                 # MEVA videos (or streamed from S3 by pose_extract --fetch)
├── meva-data-repo/       # MEVA annotations (KPF), commit 421841a7
├── manifests/            # meva_windows_v1.jsonl (build_manifest.py)
├── poses/rtmpose-m-v1/   # one .npz of keypoints per window (pose_extract.py); no pixels
├── results/              # P1.0 / P1.1 statistics
└── runs/                 # training and study runs (configs, metrics, checkpoints)
```

**MEVA** ([mevadata.org](https://mevadata.org), CC BY 4.0): public bucket
`s3://mevadata-public-01/drops-123-r13`, read anonymously (`--no-sign-request`). Never use
`drop-4-hadcv22`.

**Access.** The Drive folder is shared with the team only. A shared folder appears under "Shared
with me": add a shortcut to My Drive once (right-click → Organize → Add shortcut).

**Privacy.** Frames of people are never committed, uploaded to W&B, or shown outside a notebook
without head blur (see `configs/actions/meva_exploration.yaml` `privacy`).
