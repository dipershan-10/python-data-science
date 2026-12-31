# Git — quick reference

## The three areas
- **Working tree:** files currently being edited.
- **Staging area/index:** proposed contents for the next commit.
- **Repository:** committed snapshots and history.

## Daily commands
```bash
git status
git add FILE
git add .
git commit -m "Describe the change"
git log --oneline
git diff
git branch
git switch -c new-branch
git merge new-branch
git remote -v
git push -u origin main
```

## Important distinctions
- `git fetch` downloads remote history but does not merge it into the current branch.
- `git pull` fetches and integrates remote changes.
- `git revert` records an inverse change; `git reset` moves a branch reference.
- `.gitignore` excludes matching untracked files from normal staging; it does not automatically untrack files already committed.
