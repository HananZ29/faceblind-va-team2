# Moving a branch from the joint repository to the Team 2 repository

Both repositories have the same paths, so a branch moves by **cherry-picking its own commits**.
Authors and dates are kept. Each member moves their own branches and opens their own PR here.

```bash
# once, in a clone of faceblind-va-team2
git remote add joint https://github.com/Ahmad-Zeid/Privacy-Preserving-Intelligent-Video-Analytics.git

# per branch (example: mariam/mvit-actions)
B=mariam/mvit-actions
git fetch joint main $B
git switch -c $B origin/main
git cherry-pick --no-merges $(git rev-list --reverse --no-merges joint/main..joint/$B)
git push -u origin $B          # then open a PR into main here
```

- `--no-merges` skips "merge main into my branch" commits; `main` here already has that content.
- **Conflicts.** A commit that also touched Team 1 files (`perception/`, `serving/`, …) stops with
  "deleted in HEAD": run `git rm <those files>` and `git cherry-pick --continue`. In the notebooks'
  first cell keep this repository's lines (`BRANCH = "main"`, the `faceblind-va-team2` clone URL).
- **Nothing from Team 1 is pushed.** `git push` sends only the new commits on your branch. The
  `joint` remote is only used locally; remove it with `git remote remove joint` if you like.
- Check before pushing: `git log --format='%h %an %s' origin/main..` shows only your commits, and
  `make check` passes.
