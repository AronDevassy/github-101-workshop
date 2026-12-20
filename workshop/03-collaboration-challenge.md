# Part 3 — Collaboration Challenge (Fork → Branch → PR)

[Home](../README.md) · Previous: [Special Profile Repo](02-profile-repo.md) · [Contributors list](../challenge/CONTRIBUTORS.md)

**Time:** 1:15 – 1:45 (30 minutes)

Now contribute to **this workshop repository** using the real open-source workflow:

**Fork → Clone → Create a branch with your name → Edit the mentioned file → Push → Open a Pull Request → Instructor merges it**

```mermaid
flowchart LR
    U[(Workshop repo)] -- Fork --> F[(Your fork)]
    F -- Clone --> L[Your laptop]
    L -- Branch + Edit + Push --> F
    F -- Pull Request --> U
    U -- Merge --> M[(main)]
```

**Two golden rules:**

1. **Clone your fork** (not the instructor's repo directly).
2. Add **exactly one file**: `challenge/contributors/YOUR-USERNAME.md`. Do **not** edit `CONTRIBUTORS.md`.

> Replace `YOUR-USERNAME`, `YOUR-NAME`, and `INSTRUCTOR-USERNAME` everywhere below. Use lowercase letters and hyphens for your branch name (e.g., `rahul-sharma`).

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

### 1. Fork the workshop repo

Open `https://github.com/INSTRUCTOR-USERNAME/github-101-workshop` and click **Fork → Create fork**.

### 2. Clone your fork

Run this **outside** any existing Git repository:

```bash
git clone https://github.com/YOUR-USERNAME/github-101-workshop.git
cd github-101-workshop
git remote -v
```

Confirm that `origin` shows **your** GitHub username.

### 3. Create a branch with your own name

```bash
git switch -c YOUR-NAME
```

*(Example: `git switch -c rahul-sharma`)*

### 4. Make changes in the mentioned file

Create `challenge/contributors/YOUR-USERNAME.md` in VS Code, paste the template above, fill in your details, and **save**.

### 5. Stage, commit, and push your branch

```bash
git status
git add challenge/contributors/YOUR-USERNAME.md
git commit -m "Add YOUR-USERNAME to contributors"
git push -u origin YOUR-NAME
```

`git status` should list **only your one file**.

### 6. Submit a Pull Request

Open your fork on GitHub and click **Compare & pull request**. Double-check:

- **Base repository:** `INSTRUCTOR-USERNAME/github-101-workshop` (`main`)
- **Head repository:** `YOUR-USERNAME/github-101-workshop` (`YOUR-NAME`)

Write a short description and click **Create pull request**. The instructor will review and **merge** it!

---

## Option B: Browser only (backup if Git isn't working)

1. Click **Fork** on the instructor's repository.
2. On your fork, click the branch dropdown, type `YOUR-NAME`, and create the branch.
3. Open `challenge/contributors/` and click **Add file → Create new file**.
4. Name the file `YOUR-USERNAME.md`, paste the filled template, and commit to your `YOUR-NAME` branch.
5. Click **Contribute → Open pull request**.

---

## If changes are requested

Edit the **same file** on the **same branch** (`YOUR-NAME`), commit, and push. Your Pull Request updates automatically—do not open a new PR.
