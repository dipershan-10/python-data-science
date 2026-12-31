# Git Practice

Run these commands from the repository root:

```bash
git status
git add .
git commit -m "Add learning notes"
git log --oneline
git branch
```

Practice branching:

```bash
git switch -c practice/first-branch
# Make a change, then:
git add .
git commit -m "Practice branch commit"
git switch main
```

Only run reset or history-rewriting commands when you understand their effects.
