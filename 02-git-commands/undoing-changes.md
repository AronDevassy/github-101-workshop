# Undoing Changes

[Module 02](README.md)

> **Warning:** some of these commands permanently discard uncommitted work or rewrite history. Run `git status` first and read twice.

| Command | Use it for | History | Risk |
|---|---|---|---|
| `git restore` | Discard or unstage file changes | Unchanged | Discarded edits are lost |
| `git revert` | Undo a commit by adding a new one | Adds a commit | Low. **Safe for shared branches** |
| `git reset` | Move your branch back | Rewrites it | Higher. Unpushed, local work only |

## `git restore`

Unstage a file but keep your edits:

```bash
git restore --staged README.md
```

Discard unstaged edits to a file (**cannot be undone**):

```bash
git restore README.md
```

**Expected:** no output; `git status` reflects the change.

## `git revert`

```bash
git log --oneline
git revert COMMIT-ID
```

An editor may open with a message; save and close. **Expected:** a new commit beginning `Revert "..."`. A revert can cause a conflict if later commits changed the same lines.

## `git reset`

Undo the last commit but keep its changes staged (needs at least two commits):

```bash
git reset --soft HEAD~1
```

**Expected:** no output; the commit leaves the log and its changes remain staged.

`git reset --hard` also throws away uncommitted changes to tracked files. Beginners should avoid it.

## Do not force push shared branches

`git push --force` can erase teammates' commits. If a push is rejected, pull first and resolve any conflicts.

## Pushed a secret?

Undoing the commit is **not enough**. Revoke or rotate the secret immediately, tell your instructor, and follow [SECURITY.md](../SECURITY.md).
