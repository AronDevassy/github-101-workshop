# Remote Repositories

[Module 02](README.md)

A **remote** is a named link to another copy of the repository. `origin` is the usual name.

## `git remote -v`

- **What / when:** lists remotes and their addresses, to check where you push.
- **Expected:** two lines per remote (fetch and push), or nothing if none exist.

## `git remote add`

- **What:** adds a remote.
- **When:** you ran `git init` locally and created an **empty** repository on GitHub.
- **Syntax:** `git remote add NAME <repository-url>`

```bash
git remote add origin https://github.com/YOUR-USERNAME/my-first-project.git
```

**Expected:** no output. Check with `git remote -v`.

## `git push -u`

- **What:** uploads commits and remembers the matching remote branch.
- **When:** the first push of a branch. Afterwards, plain `git push` works.
- **Syntax:** `git push -u REMOTE BRANCH`

```bash
git push -u origin main
```

**Expected:** progress lines, then `branch 'main' set up to track 'origin/main'.`

## `git clone`

- **What:** downloads a repository, its history, and sets `origin`.
- **When:** the repository already exists on GitHub.
- **Syntax:** `git clone <repository-url>`

```bash
git clone https://github.com/YOUR-USERNAME/my-first-project.git
cd my-first-project
```

**Expected:** `Cloning into 'my-first-project'...`

## `git fetch` and `git pull`

- **`git fetch`:** downloads new commits without changing your files.
- **`git pull`:** fetches and then integrates them into your current branch.
- **When:** before starting work on a shared branch.

```bash
git pull
```

**Expected:** `Already up to date.` or a list of updated files.

If Git says the branches have **diverged** and asks how to reconcile, merging is the simplest choice for beginners: `git pull --no-rebase`.
