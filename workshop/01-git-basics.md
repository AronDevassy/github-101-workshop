# Step 2 — Git vs GitHub, Terminologies & Commands

[Home](../README.md) · Previous: [Setup](00-setup.md) · Next: [Profile README Repository](02-profile-readme.md)

**Time:** 0:15 – 0:45 (30 minutes)

---

## 1. Git vs GitHub

| | Git | GitHub |
|---|---|---|
| What it is | Version control software | Online platform hosting Git repositories |
| Runs | On your computer | On the web |
| Internet needed | No (except to push/pull) | Yes |
| Main job | Track history & snapshots | Share, review, collaborate & automate |

**Analogy:** Git is the **camera** that takes snapshots. GitHub is the **shared album** where your team views and discusses them.

## 2. How Git Works (The 3 Areas)

Think of shipping a package:

- **Working directory** — your desk (files you are editing right now).
- **Staging area** — the packing box (changes picked with `git add`).
- **Local repository** — the sealed, labelled box (a snapshot saved with `git commit`).
- **Remote (GitHub)** — the shared shelf online (`git push` / `git pull`).

```mermaid
flowchart LR
    W[Working directory] -- git add --> S[Staging area]
    S -- git commit --> L[Local repository]
    L -- git push --> R[(Remote on GitHub)]
    R -- git pull --> W
```

## 3. Essential GitHub Terminologies

| Term | Simple meaning |
|---|---|
| **Repository (Repo)** | A project folder plus its complete change history |
| **Commit** | A saved snapshot of your changes with a short message |
| **Branch** | A separate line of work so you don't break `main` |
| **Merge** | Combining changes from one branch into another |
| **Remote** | The online copy of your repo hosted on GitHub (`origin`) |
| **Clone** | Downloading a repository from GitHub to your laptop |
| **Fork** | Making your own copy of someone else's repo **on GitHub** |
| **Pull Request (PR)** | A request asking a maintainer to review and merge your branch |
| **README** | The front-page Markdown file (`README.md`) that introduces a repo |

> **Clone vs Fork:** A **fork** lives on GitHub under your account. A **clone** lives on your computer.

## 4. Commands You Will Use Today

| Command | What it does |
|---|---|
| `git --version` | Check if Git is installed |
| `git config --global user.name "YOUR-NAME"` | Set your commit name |
| `git config --global user.email "YOUR-EMAIL"` | Set your commit email |
| `git clone <url>` | Download a repository to your laptop |
| `git status` | Check which files are modified, staged, or untracked |
| `git add <file>` | Stage a file for the next commit |
| `git commit -m "Message"` | Save a snapshot locally with a message |
| `git push` | Upload your local commits to GitHub |
| `git pull` | Download and apply new commits from GitHub |
| `git switch -c <branch-name>` | Create a new branch and switch to it |
| `git branch` | List your branches (`*` marks the current one) |
| `git push -u origin <branch-name>` | Push a new branch to GitHub for the first time |
| `git log --oneline` | View a short list of past commits |

---

## Quick Check

- [ ] Can you explain **Git vs GitHub** in one sentence?
- [ ] Can you explain the difference between **fork** and **clone**?
- [ ] Do you know what `git add`, `git commit`, and `git push` do?
