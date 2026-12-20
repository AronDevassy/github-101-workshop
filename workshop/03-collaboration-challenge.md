# Step 4 — Fork, Branch, Pull Request & Merge

[Home](../README.md) · Previous: [Profile README Repository](02-profile-readme.md) · [Contributors List](../challenge/CONTRIBUTORS.md)

**Time:** 1:20 – 1:50 (30 minutes)

Now you will contribute to **this workshop repository** using the real-world open-source workflow:

**Fork → Clone your fork → Create a branch (your name) → Edit the file → Push → Open a Pull Request → Instructor merges!**

```mermaid
flowchart LR
    U[(Workshop repo)] -- Fork --> F[(Your fork)]
    F -- Clone --> L[Your laptop]
    L -- Branch & Edit --> B[Branch: your-name]
    B -- Push --> F
    F -- Pull Request --> U
    U -- Merge --> M([Live in main!])
```

**Two golden rules:**

1. Clone **your fork**, not the instructor's repository directly.
2. Add **only your own file**: `challenge/contributors/YOUR-USERNAME.md`. Do **not** edit `CONTRIBUTORS.md`.

> Replace `YOUR-USERNAME`, `YOUR-NAME`, and `INSTRUCTOR-USERNAME` below. Use lowercase letters and hyphens for your branch name (e.g., `rahul-sharma`).

---

## Step 1 — Fork the Workshop Repo

1. Open `https://github.com/INSTRUCTOR-USERNAME/github-101-workshop`.
2. Click **Fork** (top right) → **Create fork**.

## Step 2 — Clone Your Fork

Run this **outside** any existing Git repository folder:

```bash
git clone https://github.com/YOUR-USERNAME/github-101-workshop.git
cd github-101-workshop
git remote -v
```

Check that `origin` shows **your** GitHub username.

## Step 3 — Create a Branch With Your Name

Never work straight on `main`. Create a branch using **your own name** (no spaces — use hyphens):

```bash
git switch -c YOUR-NAME
git branch
```

Example: `git switch -c rahul-sharma`

## Step 4 — Create & Edit the Mentioned File

Create a new file at this exact path:

```text
challenge/contributors/YOUR-USERNAME.md
```

Paste this template inside it, fill in your details, and **save**:

```markdown
# YOUR-DISPLAY-NAME

- **Name:** YOUR-DISPLAY-NAME
- **Year:** 2nd Year
- **Domain:** AI/ML
- **GitHub:** @YOUR-USERNAME
```

*(Example filename: if your GitHub username is `rahul-dev`, the file is `challenge/contributors/rahul-dev.md`.)*

## Step 5 — Stage, Commit & Push Your Branch

```bash
git status
git add challenge/contributors/YOUR-USERNAME.md
git commit -m "Add YOUR-USERNAME to contributors"
git push -u origin YOUR-NAME
```

Confirm `git status` showed **only your one file** before committing.

## Step 6 — Submit Your Pull Request

1. Go to **your fork** on GitHub.
2. Click the yellow **Compare & pull request** button.
3. Verify:
   - **Base repository:** `INSTRUCTOR-USERNAME/github-101-workshop` (`main`)
   - **Head repository:** `YOUR-USERNAME/github-101-workshop` (`YOUR-NAME`)
4. Write a short title (e.g., `Add Rahul Sharma to contributors`) and description.
5. Click **Create pull request**.

## Step 7 — Review & Merge

The instructor will review your PR live and merge it into `main`! Once merged, your name will be added to [challenge/CONTRIBUTORS.md](../challenge/CONTRIBUTORS.md).

> **If changes are requested:** Edit the **same file** on the **same branch**, commit, and push. Your Pull Request updates automatically — do not open a new PR.

---

## Backup: Browser-Only Route (if Git fails locally)

1. Click **Fork** on the instructor's repository.
2. On your fork, click the branch dropdown (`main`), type **your name** (e.g., `rahul-sharma`), and click **Create branch**.
3. Open `challenge/contributors/`, then click **Add file → Create new file**.
4. Name the file `YOUR-USERNAME.md`, paste the filled template, and commit to **your new branch**.
5. Click **Contribute → Open pull request**.
