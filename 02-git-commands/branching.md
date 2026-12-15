# Branching

[Module 02](README.md) · Team workflow: [Module 05](../05-branches-and-pull-requests/README.md)

## `git branch`

- **What:** lists local branches.
- **When:** to check which branches exist.
- **Example:** `git branch`
- **Expected:** `* main` (the asterisk marks the current branch).

## `git switch -c`

- **What:** creates a branch and switches to it.
- **When:** before starting a new task.
- **Syntax:** `git switch -c BRANCH-NAME`

```bash
git switch -c feature/about-me
```

**Expected:** `Switched to a new branch 'feature/about-me'`

## `git switch`

- **What:** moves to an existing branch.
- **Example:** `git switch main`
- **Expected:** `Switched to branch 'main'`

Commit your work before switching.

## `git merge`

- **What:** brings another branch's commits into the current branch.
- **When:** the work on that branch is ready.

```bash
git switch main
git merge feature/about-me
```

**Expected:** `Fast-forward` or a new merge commit.

## `git branch -d`

- **What:** deletes a branch that is already merged.
- **Example:** `git branch -d feature/about-me`
- **Expected:** `Deleted branch feature/about-me`. Git refuses if the work is not merged, which protects you.

```mermaid
gitGraph
    commit id: "Initial commit"
    branch feature/about-me
    commit id: "Add about me"
    commit id: "Fix typo"
    checkout main
    merge feature/about-me
```

Older tutorials use `git checkout -b`. It also works.
