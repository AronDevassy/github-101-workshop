# Part 1 — Git Basics & Your First Push

[Home](../README.md) · Pre-work: [Setup](00-setup.md) · Next: [Branches & Pull Requests](02-branches-and-prs.md)

**Time:** 0:10 – 0:55 (45 minutes)

## Goals

- Explain what version control does and the difference between **Git** and **GitHub**.
- Understand the 3 local areas: working directory, staging area, local repository.
- Create a repository on GitHub, clone it, make a commit, push it, and pull a change.

---

## Git vs GitHub

| | Git | GitHub |
|---|---|---|
| What it is | Version control software | Online platform hosting Git repositories |
| Runs | On your computer | On the web |
| Internet needed | No (except to push/pull) | Yes |
| Main job | Track history & snapshots | Share, review, collaborate & automate |

**Analogy:** Git is the **camera** that takes snapshots. GitHub is the **shared album** where your team views and discusses them.

## The core workflow

Think of a **packing box**:

- **Working directory** — your desk (files you are editing right now).
- **Staging area** — the packing box (changes chosen for the next commit).
- **Local repository** — the sealed, labelled box (a commit snapshot).
- **Remote (GitHub)** — the shared shelf online.

```mermaid
flowchart LR
    W[Working directory] -- git add --> S[Staging area]
    S -- git commit --> L[Local repository]
    L -- git push --> R[(Remote on GitHub)]
    R -- git pull --> W
```

---

## Hands-on: Your first repository

### Step 1 — Create the repository on GitHub

1. Click **+ → New repository** on GitHub.
2. Name it `github-101-practice`.
3. Select **Public**.
4. Check **Add a README file**.
5. Click **Create repository**.

### Step 2 — Clone it to your laptop

Replace `YOUR-USERNAME` with your GitHub username:

```bash
git clone https://github.com/YOUR-USERNAME/github-101-practice.git
cd github-101-practice
git status
```

### Step 3 — Create a file and make your first commit

Open the folder in VS Code (`code .`), create a file named `about-me.md`, add two lines about yourself, and save it:

```markdown
# About me
I am an engineering student learning Git and GitHub.
```

Now stage and commit it:

```bash
git status
git add about-me.md
git status
git commit -m "Add about-me page"
git log --oneline
```

Notice how `about-me.md` moves from **untracked** → **Changes to be committed** → recorded in `git log`.

### Step 4 — Push to GitHub

```bash
git push
```

Refresh your repository page on GitHub. Your `about-me.md` file and commit message should now appear!

### Step 5 — Pull a change from GitHub

1. On GitHub, click `README.md`, click the **pencil icon** (Edit), add one sentence, and click **Commit changes**.
2. Back in your terminal, pull that change down:

```bash
git pull
```

### Optional: Undo safely

If you ever want to undo a commit that has already been pushed, **revert** it (this creates a new commit that reverses the change without rewriting history):

```bash
git log --oneline
git revert COMMIT-ID
```

---

## Quick check

- [ ] `about-me.md` is visible on GitHub.
- [ ] `git pull` brought down the edit you made in the browser.
- [ ] You can explain the difference between `git add`, `git commit`, and `git push`.

