# Git & GitHub Cheat Sheet

[Home](README.md)

Keep this page bookmarked after the workshop.

## Essential commands

| Task | Command |
|---|---|
| Check Git version | `git --version` |
| Set name | `git config --global user.name "YOUR-NAME"` |
| Set email | `git config --global user.email "YOUR-EMAIL"` |
| Default branch `main` | `git config --global init.defaultBranch main` |
| Start a new repo | `git init` |
| Copy a repo | `git clone <url>` |
| Check state / changes | `git status`, `git diff` |
| Stage a file / all files | `git add FILE`, `git add .` |
| Save a snapshot | `git commit -m "Clear message"` |
| View short history | `git log --oneline` |
| List branches | `git branch` |
| Create & switch branch | `git switch -c feature/name` |
| Switch branch | `git switch main` |
| Merge branch into current | `git merge feature/name` |
| Delete merged branch | `git branch -d feature/name` |
| Show remotes | `git remote -v` |
| First push on a branch | `git push -u origin <branch>` |
| Push / Pull | `git push`, `git pull` |
| Unstage a file | `git restore --staged FILE` |
| Discard edits (destructive) | `git restore FILE` |
| Undo a pushed commit safely | `git revert COMMIT-ID` |
| Cancel a merge | `git merge --abort` |

## Common errors & fixes

| Error message | Likely cause | Fix |
|---|---|---|
| `git: command not found` | Git not installed or terminal not restarted | Install Git and reopen terminal |
| `fatal: not a git repository` | Wrong folder | `cd` into the project folder |
| `Author identity unknown` | Name/email not set | Run the two `git config` commands above |
| `src refspec main does not match any` | No commit yet, or branch named `master` | Commit first; check `git branch` |
| `Password authentication is not supported` | Used GitHub password in terminal | Use Git Credential Manager, `gh auth login`, or SSH |
| `Permission denied` / `403` | Pushing to someone else's repo | Clone **your fork**; check `git remote -v` |
| `[rejected] ... fetch first` | Remote has commits you don't | Run `git pull --no-rebase`, then `git push` |
| `CONFLICT (content)` | Same line edited differently | Remove `<<<<<<<`, `=======`, `>>>>>>>`, then `git add` & `git commit` |

**Never** use `git push --force` on a shared branch.

## Terminal basics

| Task | Git Bash / macOS / Linux | PowerShell |
|---|---|---|
| Where am I? | `pwd` | `pwd` |
| List all files | `ls -a` | `ls -Force` |
| Enter / go up a folder | `cd folder`, `cd ..` | `cd folder`, `cd ..` |
| Create a folder | `mkdir folder` | `mkdir folder` |

## Quick glossary

- **Repository** — A project folder plus its full history.
- **Commit** — A saved snapshot with a message.
- **Branch** — A separate line of work.
- **Clone vs Fork** — A **fork** lives on GitHub under your account; a **clone** lives on your computer.
- **Pull Request (PR)** — A request to review and merge your branch.

## Beyond the basics (explore after the workshop)

| Feature | What it is for |
|---|---|
| **GitHub Profile README** | Create a public repo named `YOUR-USERNAME` with a `README.md` to introduce yourself on your profile |
| **Issues** | Track bugs, tasks, and ideas |
| **GitHub Pages** | Host free static websites directly from a repository |
| **GitHub Actions** | Automate tests, linting, and deployments |
| **Projects** | Kanban boards and task lists linked to Issues and PRs |

## Keep learning

- [Learn Git Branching](https://learngitbranching.js.org/) — interactive visual playground
- [Pro Git Book (free)](https://git-scm.com/book/en/v2) — deep reference
- [GitHub Docs](https://docs.github.com/) — official documentation
- [GitHub Markdown Guide](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) — formatting READMEs

