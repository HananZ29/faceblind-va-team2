# How we work

Three people, one framework, a few weeks. The process below keeps `main` working and lets each of us
push our own work. Rules everyone must follow are in [AGENTS.md](AGENTS.md); this file is the how-to.
If something slows us down, propose a change in a PR.

## 1. Branches

1. **Start a task:** create a branch off `main` named `<name>/<topic>`, e.g. `tia/gru-ownership`.
2. **Finish it:** open a PR. Wait for the checks to pass and a teammate to look at it.
3. **Merge.** The branch is deleted automatically.

Keep branches short (a few days) and pull the latest `main` into yours every day or so. Unfinished
work that breaks nothing can be merged switched off in config (`enabled: false`).

Work that started in the original course repository moves here with
[docs/branch-transfer.md](docs/branch-transfer.md); each member moves and pushes their own branches.

## 2. Issues, PRs, reviews

1. **Issue first** for anything larger than a fix, with the role (P1/P2/P3/Shared) and a type label
   (`experiment`, `feature`, `bug`, `data`, `docs`). Experiments use the **Experiment** template.
2. **Branch** from up-to-date `main`. Link the issue in the PR (`Closes #12`).
3. **PR** using the template. Keep it small: one concern, aim for < 400 changed lines.
4. **CI** (`make check`: ruff + pytest, plus fixture validation) should be green.
5. **Review.** CODEOWNERS requests the right person. Reviewers check the PR checklist: no
   data/weights, no forbidden licenses, contracts untouched (or properly agreed), thresholds in config.
6. **Merge.** Squash and merge by default; a merge commit when the individual commits matter.

**Shared folders** (`contracts/`, `configs/`, root files): get a look from the whole team.

## 3. Training on Colab

The rule: **code lives in the repo, the notebook is a thin driver.**

```python
# 1. Secrets from the Colab Secrets panel (key icon), never pasted into cells
from google.colab import userdata; import os
GH_TOKEN = userdata.get("GH_TOKEN")              # read-only token for this private repo
os.environ["WANDB_API_KEY"] = userdata.get("WANDB_API_KEY")

# 2. Get the code at a known branch
BRANCH = "main"
!git clone -q -b $BRANCH https://$GH_TOKEN@github.com/HananZ29/faceblind-va-team2.git repo
%cd repo
!pip install -q -e ".[behavior,tracking]"       # keeps Colab's own torch

# 3. Data from the shared Drive
from google.colab import drive; drive.mount("/content/drive")
DATA_ROOT = "/content/drive/MyDrive/faceblind-va/data"

# 4. Run — all logic is in the package
from behavior.actions.train import main
main(["--config", "configs/actions/stgcn_pose.yaml", "--pose-dir", f"{DATA_ROOT}/poses/rtmpose-m-v1",
      "--out-dir", f"{DATA_ROOT}/runs/stgcn", "--seed", "0"])
```

- Working examples: `notebooks/team2/hz-*.ipynb`.
- **`GH_TOKEN`**: the repo is private, so each person creates a GitHub **classic** personal access
  token with the `repo` scope and a short expiry, and stores it in Colab Secrets. Never share it.
- **Colab from VS Code** (Google's Colab extension): Secrets don't work there. Ask for tokens with
  `getpass`, and upload the code as one file made with `git bundle create outputs/faceblind.bundle HEAD`.
- **Fix a bug you find on Colab in the repo, not the notebook**: edit locally, push to your branch,
  `!git pull` in Colab, re-run.
- Name notebooks `notebooks/team2/<initials>-<topic>.ipynb`. One owner per notebook. Outputs are
  stripped automatically by the pre-commit hook.
- **Save checkpoints to Drive or W&B as you go.** Colab sessions die; resume from the last checkpoint.

## 4. Experiments

- **Config-driven.** Every run is fully described by a YAML file in `configs/<component>/` plus a seed.
- **W&B** project `faceblind-va`. Each run logs git commit, config, data version, seed and metrics.
  Name runs `<component>-<variant>-s<seed>`, e.g. `stgcn-pose-w32-s1`.
- **Never log images or video of people to W&B** unless head-blurred and checked by a person.
- **Test sets are frozen.** The split is recorded in `data/splits/` (IDs only) and changing it is a
  decision record. Choose on val; score test once.
- **Results that go in the report** must point at a W&B run (and therefore a commit).

## 5. Where things are stored

| What | Where |
|---|---|
| Code, configs, schemas, tiny fixtures, split *ID lists* | this repo |
| MEVA clips | public S3 `s3://mevadata-public-01`, via `data/scripts/`, cached on Drive |
| Poses, manifests, labels, run folders | shared private Google Drive `faceblind-va/data/` |
| Model weights, checkpoints | Drive (and W&B artifacts) |
| Experiment metrics | W&B |

## 6. Shared knowledge

When you discover something the team needs (a gotcha, a GPU memory number), add a line to the
relevant `AGENTS.md` in your PR. Decisions go in `docs/decisions/`. Personal notes go in
`AGENTS.local.md` (gitignored).
