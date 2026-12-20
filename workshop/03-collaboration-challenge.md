# Part 3 — Collaboration Challenge

[Home](../README.md) · Previous: [Branches & PRs](02-branches-and-prs.md) · [Contributors list](../challenge/CONTRIBUTORS.md)

**Time:** 1:25 – 1:50 (25 minutes)

Now contribute to a shared repository you do **not** own using the standard open-source workflow: **Fork → Branch → Commit → Push → Pull Request**.

```mermaid
flowchart LR
    U[(Instructor repo)] -- Fork --> F[(Your fork)]
    F -- Clone --> L[Your laptop]
    L -- Push --> F
    F -- Pull Request --> U
```

**Two golden rules:**

1. Clone **your fork** (not the instructor's repo directly).
2. Add **exactly one new file**: `challenge/contributors/YOUR-USERNAME.md`. Do **not** edit `CONTRIBUTORS.md`.

> Replace `YOUR-USERNAME` and `INSTRUCTOR-USERNAME` everywhere below.

---

## Contribution template

Copy this block into `challenge/contributors/YOUR-USERNAME.md` and replace the values:

```markdown
# YOUR-DISPLAY-NAME

- **Name:** YOUR-DISPLAY-NAME
- **Year:** 2nd Year
- **Domain:** AI/ML
- **GitHub:** @YOUR-USERNAME
```

---

## Option A: Command line (recommended)

### 1. Fork

Open `https://github.com/INSTRUCTOR-USERNAME/github-101-workshop` and click **Fork → Create fork**.

### 2. Clone your fork

Run this **outside** any existing Git repository:

```bash
git clone https://github.com/YOUR-USERNAME/github-101-workshop.git
cd github-101-workshop
git remote -v
```

Verify that `origin` points to **your** GitHub username.

### 3. Create a branch

```bash
git switch -c add-contributor/YOUR-USERNAME
```

### 4. Add your file

Create `challenge/contributors/YOUR-USERNAME.md` in VS Code, paste the template above, fill it in, and save.

### 5. Stage, commit, and push

```bash
git status
git add challenge/contributors/YOUR-USERNAME.md
git commit -m "Add YOUR-USERNAME to contributors"
git push -u origin add-contributor/YOUR-USERNAME
```

`git status` should list **only your one file**.

### 6. Open the Pull Request

Go to your fork on GitHub and click **Compare & pull request**. Double-check:

- **Base repository:** `INSTRUCTOR-USERNAME/github-101-workshop` (`main`)
- **Head repository:** `YOUR-USERNAME/github-101-workshop` (`add-contributor/YOUR-USERNAME`)

Write a short description and click **Create pull request**.

---

## Option B: Browser only (backup if Git isn't working)

1. Click **Fork** on the instructor's repository.
2. On your fork, open the branch dropdown, type `add-contributor/YOUR-USERNAME`, and create the branch.
3. Navigate to `challenge/contributors/` and click **Add file → Create new file**.
4. Name the file `YOUR-USERNAME.md`, paste the filled template, and commit to your branch.
5. Click **Contribute → Open pull request**.

---

## If changes are requested

Edit the **same file** on the **same branch**, commit, and push. Your pull request updates automatically — do not open a new PR.
