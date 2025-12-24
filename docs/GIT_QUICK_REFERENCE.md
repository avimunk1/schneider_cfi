# Git Quick Reference

## Check Current Branch

### Method 1: Simple (Recommended)
```bash
git branch --show-current
```
Output: `develop/production-features`

### Method 2: With All Branches
```bash
git branch
```
Output:
```
  main
* develop/production-features  ← * shows current branch
```

### Method 3: Full Status
```bash
git status
```
Output:
```
On branch develop/production-features
nothing to commit, working tree clean
```

### Method 4: Short Status
```bash
git branch --show-current && git status --short
```

---

## Common Git Commands for This Project

### Branch Management

```bash
# See current branch
git branch --show-current

# List all branches
git branch -a

# Switch to main
git checkout main

# Switch to development branch
git checkout develop/production-features

# Create and switch to new branch
git checkout -b feature/my-feature

# Create feature branch from develop
git checkout develop/production-features
git checkout -b feature/my-new-feature
```

### Checking Status

```bash
# Full status
git status

# Short status
git status -s

# See what changed
git diff

# See last commits
git log --oneline -10

# See commits on current branch not in main
git log main..HEAD --oneline
```

### Committing Changes

```bash
# See what will be committed
git status

# Add all changes
git add -A

# Add specific file
git add path/to/file

# Commit with message
git commit -m "feat: your message here"

# Amend last commit (if you forgot something)
git commit --amend
```

### Pushing Changes

```bash
# Push current branch
git push origin develop/production-features

# Push and set upstream
git push -u origin develop/production-features

# Check what would be pushed (dry run)
git push --dry-run
```

### Viewing Differences

```bash
# See differences between branches
git diff main..develop/production-features

# See files changed between branches
git diff main..develop/production-features --name-only

# See commits not in main
git log main..develop/production-features --oneline
```

### Safety Checks

```bash
# Check which branch before committing
git branch --show-current

# Check what will be committed
git diff --cached

# Check if on correct branch before merge
git branch --show-current
# Should show: develop/production-features (not main!)
```

---

## Project Branch Strategy

```
main (production - Railway deploys from here)
  ├── develop/production-features (base development branch)
  │    ├── feature/database-layer
  │    ├── feature/semantic-search
  │    └── feature/board-editing
  └── Other features...
```

### Rules for This Project

1. ⚠️ **NEVER commit directly to main** (production users!)
2. ✅ **Always work on develop/production-features** or feature branches
3. ✅ **Create feature branches from develop/production-features**
4. ✅ **Merge features to develop/production-features first**
5. ⚠️ **Only merge to main when fully tested and ready for production**

---

## Quick Workflow for Team Members

### Starting Work

```bash
# 1. Make sure you're on development branch
git checkout develop/production-features

# 2. Get latest changes
git pull origin develop/production-features

# 3. Create your feature branch
git checkout -b feature/my-task

# 4. Check you're on the right branch
git branch --show-current
# Should show: feature/my-task
```

### During Work

```bash
# Check current branch frequently
git branch --show-current

# Commit often
git add -A
git commit -m "wip: progress on my task"
```

### Finishing Work

```bash
# 1. Make sure all work is committed
git status  # Should be clean

# 2. Switch to development branch
git checkout develop/production-features

# 3. Update development branch
git pull origin develop/production-features

# 4. Merge your feature
git merge feature/my-task

# 5. Push to remote
git push origin develop/production-features

# 6. Delete feature branch (optional)
git branch -d feature/my-task
```

---

## Emergency: "I'm on the wrong branch!"

### If you committed to main by mistake:

```bash
# DON'T PANIC! Don't push!

# 1. Check where you are
git branch --show-current

# 2. If you haven't pushed yet:
git log --oneline -3  # Note the commit hash

# 3. Switch to correct branch
git checkout develop/production-features

# 4. Cherry-pick your commits
git cherry-pick <commit-hash>

# 5. Go back to main and reset
git checkout main
git reset --hard origin/main
```

### If you're not sure what branch you're on:

```bash
# This will tell you everything
git status

# This shows just the branch name
git branch --show-current

# This shows your recent commits
git log --oneline -5
```

---

## Visual Branch Tools

### In Terminal

```bash
# Pretty graph of branches
git log --graph --oneline --all --decorate

# See branch relationships
git log --graph --oneline --all -10
```

### In Your Editor

- **VS Code**: Bottom left corner shows current branch
- **Cursor**: Bottom left corner shows current branch
- **Terminal Prompt**: Can be configured to show branch

---

## Pro Tips

### Add Branch to Your Terminal Prompt

Add to your `~/.zshrc` (macOS) or `~/.bashrc` (Linux):

```bash
# Show git branch in prompt
parse_git_branch() {
    git branch 2> /dev/null | sed -e '/^[^*]/d' -e 's/* \(.*\)/(\1)/'
}
export PS1="\u@\h \[\033[32m\]\w\[\033[33m\]\$(parse_git_branch)\[\033[00m\] $ "
```

Then your terminal will show:
```
avimunk@Mac ~/project (develop/production-features) $
```

### Quick Alias

Add to `~/.zshrc` or `~/.bashrc`:

```bash
alias gb='git branch --show-current'
alias gs='git status'
alias gl='git log --oneline -10'
```

Then just type `gb` to see your branch!

---

## Summary - Most Used Commands

```bash
# Check branch
git branch --show-current

# See status
git status

# Add and commit
git add -A
git commit -m "your message"

# Push
git push origin develop/production-features

# Switch branches
git checkout main
git checkout develop/production-features
```

---

**Last Updated:** December 14, 2025  
**For:** Schneider CFI Project

