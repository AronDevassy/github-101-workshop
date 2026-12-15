# Command Cheat Sheet

[Module 02](README.md)

| Task | Command |
|---|---|
| Check version | `git --version` |
| Set name | `git config --global user.name "YOUR-NAME"` |
| Set email | `git config --global user.email "YOUR-EMAIL"` |
| New repository | `git init` |
| Copy repository | `git clone <repository-url>` |
| What changed? | `git status`, `git diff` |
| Stage | `git add FILE`, `git add .` |
| Commit | `git commit -m "Message"` |
| History | `git log --oneline` |
| List branches | `git branch` |
| New branch | `git switch -c feature/about-me` |
| Change branch | `git switch main` |
| Merge | `git merge feature/about-me` |
| Show remotes | `git remote -v` |
| Add remote | `git remote add origin <repository-url>` |
| First push | `git push -u origin main` |
| Later | `git push`, `git pull` |
| Unstage | `git restore --staged FILE` |
| Discard edits (destructive) | `git restore FILE` |
| Undo a shared commit | `git revert COMMIT-ID` |
| Cancel a merge | `git merge --abort` |
| Help | `git help commit` |
