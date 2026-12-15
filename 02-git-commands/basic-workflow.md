# Basic Workflow

[Module 02](README.md)

## `mkdir` and `cd`

- **What / when:** shell commands that create a folder and move into it, when starting a project.
- **Syntax:** `mkdir NAME`, `cd NAME`

```bash
mkdir my-first-project
cd my-first-project
```

**Expected:** your prompt shows the new folder.

## `git init`

- **What:** turns the current folder into a repository by creating a hidden `.git` folder.
- **When:** once, for a new project that you did not clone.
- **Syntax:** `git init`

**Expected:** `Initialized empty Git repository in .../my-first-project/.git/`

Deleting `.git` deletes the local history.

## `git status`

- **What:** shows the branch, staged changes and unstaged changes.
- **When:** before and after almost everything.
- **Syntax / example:** `git status`

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
```

## `git add`

- **What:** stages changes for the next commit.
- **When:** after editing, to choose what to save.
- **Syntax:** `git add FILE` or `git add .`

```bash
git add README.md
git add .
```

**Expected:** no output. `git status` lists the files under "Changes to be committed". `git add .` stages everything under the current folder, so check first. A `.gitignore` file keeps unwanted files out.

## `git commit`

- **What:** saves the staged changes as a snapshot.
- **When:** after one small, logical piece of work.
- **Syntax:** `git commit -m "Message"`

```bash
git commit -m "Initial commit"
```

**Expected:** a summary with the branch, a short ID and the number of files changed.

## `git diff`

- **What:** shows line-by-line changes.
- **When:** before staging (`git diff`) or before committing (`git diff --staged`).
- **Expected:** removed lines start with `-`, added lines with `+`.

## `git log`

- **What:** shows commit history.
- **When:** to see what happened and find a commit ID.
- **Syntax:** `git log` or `git log --oneline`

```text
$ git log --oneline
9f8e7d6 (HEAD -> main) Add contact section
a1b2c3d Initial commit
```

`git log` adds author and date. Press `q` to exit.
