# 1. Version Control with Git

**Provider:** Udacity  
**Course resource:** [Udacity course enrollment](https://udacity.com/enrollment/ud123)  
**Certificate:** No certificate file was supplied for this course.

## Course overview

Version control records changes to files over time. Git lets a developer create snapshots (commits), inspect earlier work, work safely on separate branches, combine changes, and recover from mistakes. A Git repository is the project folder together with its version history.

## What this course covers and key takeaways

### 1. What is version control?
- Track who changed files, what changed, and when.
- Compare versions and restore earlier work.
- Collaborate without relying on manually named copies such as `final_v2_really_final`.
- Git is distributed: each clone contains the repository history.

### 2. Create a Git repository

```bash
git --version
git init
git status
git add README.md
git commit -m "Add project README"
```

`git init` creates a repository, `git add` stages changes, and `git commit` saves the staged snapshot. Configure identity once if Git asks:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### 3. Review repository history

```bash
git log
git log --oneline --graph --decorate --all
git show HEAD
git diff
git diff --staged
```

`git log` lists commits; `git show` inspects a commit; `git diff` compares working-tree changes; `git diff --staged` shows staged changes.

### 4. Add commits

A reliable cycle is: edit → inspect with `git status`/`git diff` → stage with `git add` → commit with a clear message. Prefer small commits that describe one logical change.

```bash
git add courses/01-version-control-with-git
git commit -m "Document Git fundamentals"
```

### 5. Tagging, branching, and merging

- A **branch** is a movable pointer to a line of development.
- A **merge** integrates another branch into the current branch.
- A **tag** names a particular commit, often for a release.

```bash
git switch -c feature/git-notes
# make changes, then commit
git add .
git commit -m "Add Git notes"
git switch main
git merge feature/git-notes
git tag -a v1.0 -m "First learning repository release"
```

### 6. Undoing changes

Choose the least destructive command that achieves the goal.

| Situation | Command | Effect |
|---|---|---|
| Unstage a file | `git restore --staged FILE` | Removes it from staging; keeps edits |
| Discard unstaged edits | `git restore FILE` | Replaces working copy with last committed version |
| Create an undo commit | `git revert COMMIT` | Safely reverses a commit with a new commit |
| Move branch pointer | `git reset` | Rewrites local history; use carefully |
| Amend last commit | `git commit --amend` | Replaces the latest commit |

**Caution:** `git reset --hard` permanently discards uncommitted work. Avoid rewriting commits already shared with others unless the team agrees.

## Practical outcomes

After practicing these topics, you should be able to initialize a repository, stage and commit changes, inspect history, create branches and tags, merge work, and select an appropriate recovery command.

## Practice checklist

- [ ] Create a practice repository and make three commits.
- [ ] Inspect the history with `git log --oneline`.
- [ ] Create a branch, make a change, and merge it.
- [ ] Add an annotated tag.
- [ ] Practice `git revert` on a disposable test commit.
- [ ] Explain the difference between `git revert` and `git reset`.

See [Git practice commands](../../examples/git_practice.md).
