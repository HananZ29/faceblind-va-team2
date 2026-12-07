# notebooks/

Thin drivers for Colab and quick exploration. **All reusable logic goes in the packages**
(`behavior/`, `evaluation/`); a notebook clones the repo, installs it, sets paths and secrets, and
calls functions. See CONTRIBUTING.md §3.

- Name: `team2/<initials>-<topic>.ipynb`. One owner per notebook.
- Outputs are stripped on commit (nbstripout hook). Never commit images of people.
- Delete notebooks that are no longer used; the W&B run is the record of what happened.
