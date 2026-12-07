# Moving a branch from the original course repository

Our work started in the joint course repository. Both repositories have the same paths for our
files, so a branch moves by **cherry-picking its own commits**. Authors and dates are kept. Each
member moves their own branches and opens their own PR here.

```bash
# once, in a clone of faceblind-va-team2
git remote add course https://github.com/Ahmad-Zeid/Privacy-Preserving-Intelligent-Video-Analytics.git

# per branch (example: mariam/mvit-actions)
B=mariam/mvit-actions
git fetch course main $B
git switch -c $B origin/main
git cherry-pick --no-merges $(git rev-list --reverse --no-merges course/main..course/$B)
git push -u origin $B          # then open a PR into main here
```

- `--no-merges` skips "merge main into my branch" commits; `main` here already has that content.
- **Conflicts.** A commit that also touched files that are not part of this repository (the
  perception or serving code, its configs or docs) stops with "deleted in HEAD": run
  `git rm <those files>` and `git cherry-pick --continue`. In the notebooks' first cell keep this
  repository's lines (`BRANCH = "main"`, the `faceblind-va-team2` clone URL).
- **Code that read `configs/perception.yaml`** must read `configs/input_contract.yaml` instead
  (same values: `sample_fps`, `pose.model`, `pose.input_size`, `pose.keypoint_threshold`).
- **Only your commits are pushed.** `git push` sends the new commits on your branch. The `course`
  remote is only used locally; remove it with `git remote remove course` if you like.
- Check before pushing: `git log --format='%h %an %s' origin/main..` shows only your commits, and
  `make check` passes.
