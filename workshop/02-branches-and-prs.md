# Part 2 — Branches, Pull Requests & Merge Conflicts

[Home](../README.md) · Previous: [Git basics](01-git-basics.md) · Next: [Collaboration challenge](03-collaboration-challenge.md)

**Time:** 1:00 – 1:25 (25 minutes)

## Goals

- Create a feature branch so `main` always stays working.
- Push a branch and open, review, and merge a **Pull Request (PR)**.
- See what a **merge conflict** looks like and how to resolve it calmly.

---

## Why branches?

A **branch** is a safe, separate line of development. Imagine building a college fest website: you don't want half-finished registration code breaking the live homepage.

```mermaid
gitGraph
    commit id: "Initial"
    branch feature/skills
    commit id: "Add skills.md"
    checkout main
    merge feature/skills id: "Merge PR"
```

---

## Hands-on: Branch and Pull Request

Work inside your `github-101-practice` folder from Part 1.

### Step 1 — Create and switch to a new branch

```bash
git switch -c feature/skills
git branch
```

The `*` shows you are now on `feature/skills`.

### Step 2 — Add a file and commit on the branch

Create `skills.md` in VS Code and save it:

```markdown
# Skills
- Learning: Git, GitHub
- Interested in: YOUR-DOMAIN
```

Stage, commit, and push the branch to GitHub:

```bash
git add skills.md
git commit -m "Add skills file"
git push -u origin feature/skills
```

### Step 3 — Open and merge a Pull Request

1. Open your repository on GitHub and click **Compare & pull request**.
2. Check **base:** `main` ← **compare:** `feature/skills`.
3. Write a clear title and short description (what changed and why).
4. Click **Create pull request**.
5. Open the **Files changed** tab to review your diff, then click **Merge pull request → Confirm merge**.

### Step 4 — Sync your local `main` branch

```bash
git switch main
git pull
git branch -d feature/skills
```

`skills.md` is now on `main` both locally and on GitHub, and the old branch is cleaned up.

---

## Understanding Merge Conflicts

A conflict happens when two branches edit **the same line** differently. Git stops and asks a human to decide — nothing is broken.

### Quick demo (run in a new throwaway folder)

```bash
mkdir conflict-demo
cd conflict-demo
git init
echo "Event date: TBA" > README.md
git add README.md
git commit -m "Add date placeholder"

git switch -c feature/date-a
echo "Event date: 10 March" > README.md
git commit -am "Set date to 10 March"

git switch main
git switch -c feature/date-b
echo "Event date: 12 March" > README.md
git commit -am "Set date to 12 March"

git switch main
git merge feature/date-a
git merge feature/date-b
```

Git reports `CONFLICT (content)` and writes conflict markers into `README.md`:

```text
<<<<<<< HEAD
Event date: 10 March
=======
Event date: 12 March
>>>>>>> feature/date-b
```

| Marker | Meaning |
|---|---|
| `<<<<<<< HEAD` to `=======` | Version on your current branch |
| `=======` to `>>>>>>>` | Version being merged in |

### How to resolve it

1. Decide the right content (talk to your teammate in a real project).
2. Edit the file to keep only the final text and **delete all three marker lines**.
3. Save, stage, and commit:

```bash
git add README.md
git commit -m "Resolve event date conflict"
```

Stuck mid-merge? Run `git merge --abort` to safely cancel.

---

## Quick check

- [ ] You created a branch, pushed it, and merged a pull request.
- [ ] You pulled the merged changes back to local `main`.
- [ ] You know what `<<<<<<<`, `=======`, and `>>>>>>>` mean.

