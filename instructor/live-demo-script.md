# Live Demo Script

[Instructor guide](README.md)

Replace `INSTRUCTOR-USERNAME`, `YOUR-NAME`, `YOUR-EMAIL` and `COMMIT-ID`. Enlarge your terminal font, use a clean folder, and never display tokens or passwords.

## Demo 1: Check and configure Git

| Type | What happens | Students see | If it fails |
|---|---|---|---|
| `git --version` | Prints the version | `git version 2.x.x` | Install Git, reopen terminal |
| `git config --global user.name "YOUR-NAME"` | Saves name | No output | Check the quotes |
| `git config --global user.email "YOUR-EMAIL"` | Saves email | No output | Run again to correct |
| `git config --global init.defaultBranch main` | Sets first branch name | No output | Git before 2.28 ignores it: update Git |
| `git config --list` | Lists settings | Your values | Press `q` to leave the pager |

## Demo 2: Create a repository on GitHub

1. **+ → New repository**, name `github-101-demo`, **Public**.
2. Select **Add a README file**, then **Create repository**.

**Students see:** a page with `README.md`. Students use the name `github-101-practice`.

**If it fails:** "name already exists" means pick the existing one or another name. No verification email: check spam.

## Demo 3: Clone, commit and push

| Type | What happens | Students see | If it fails |
|---|---|---|---|
| `git clone https://github.com/INSTRUCTOR-USERNAME/github-101-demo.git` | Downloads the repository | `Cloning into 'github-101-demo'...` | Check URL spelling and network |
| `cd github-101-demo` | Enters it | Prompt changes | Run `ls` to find the folder |
| `git status` | Reports state | `working tree clean` | Confirm you are inside the folder |
| `echo "I like building things." > about-me.md` | Creates a file (Git Bash, macOS, Linux) | No output | Create it in VS Code |
| `git status` | Shows the new file | `Untracked files: about-me.md` | Save the file |
| `git add about-me.md` | Stages it | No output | Check the file name |
| `git commit -m "Add about me"` | Records snapshot | `1 file changed` | Configure identity |
| `git log --oneline` | Shows history | Two commits | Press `q` |
| `git remote -v` | Shows the remote | `origin` fetch and push lines | Re-clone |
| `git push` | Uploads | `main -> main` | See [authentication](../00-getting-started/installation.md#signing-in-from-the-terminal) |

Refresh the browser: the file appears. Then edit `README.md` on GitHub, commit, and type:

| Type | What happens | Students see | If it fails |
|---|---|---|---|
| `git pull` | Brings the web commit down | `Fast-forward` | Commit local edits first; if diverged, `git pull --no-rebase` |

Optional safe undo:

| Type | What happens | Students see | If it fails |
|---|---|---|---|
| `git log --oneline` | Find the newest "Add..." or other commit ID | A list | Press `q` |
| `git revert COMMIT-ID` | New commit that reverses it | Editor, then `Revert "..."` | Vim: Esc, `:wq`. For conflicts: `git revert --abort` |

## Demo 4: Branch and pull request

| Type | What happens | Students see | If it fails |
|---|---|---|---|
| `git switch -c feature/homepage` | New branch | `Switched to a new branch` | If it exists, `git switch feature/homepage` |
| `git branch` | Lists branches | `*` on the new one | Press `q` if paged |
| `echo "# College Fest" > homepage.md` | New page | No output | Use VS Code |
| `git add homepage.md` | Stages | No output | Check name |
| `git commit -m "Add homepage"` | Commits on branch | `1 file changed` | Check `git status` |
| `git push -u origin feature/homepage` | Publishes branch | A link to create a PR | Check sign-in |

On GitHub: **Compare & pull request**, write what and why, show **Files changed**, comment on a line, **Merge pull request**. Then:

| Type | What happens | Students see | If it fails |
|---|---|---|---|
| `git switch main` | Back to main | `homepage.md` disappears from the folder | Commit pending edits |
| `git pull` | Gets the merge | `homepage.md` returns | Check the PR was merged |
| `git branch -d feature/homepage` | Cleans up | `Deleted branch` | Pull first |

## Demo 5: Merge conflict

Follow [the safe demonstration](../05-branches-and-pull-requests/merge-conflicts.md) command by command, in a folder **outside** any repository.

**Students see:** `CONFLICT (content)` and markers in VS Code.

**If it fails:** no conflict usually means both branches were not created from `main`. Delete the throwaway folder and restart. If stuck mid-merge, `git merge --abort`.

## Demo 6: Fork and contribute

Use a student volunteer or a colleague, because you cannot fork your own repository into the same account. Follow [the instructions](../06-collaboration-challenge/instructions.md).

| Type (volunteer replaces YOUR-USERNAME) | What happens | Students see | If it fails |
|---|---|---|---|
| `git clone https://github.com/YOUR-USERNAME/github-101-workshop.git` | Clones the fork | Cloning message | Fork first |
| `cd github-101-workshop` | Enters it | Prompt changes | Check folder |
| `git switch -c add-contributor/YOUR-USERNAME` | Branch | Switched message | Check for typos |
| Create the file in VS Code | Adds contribution | New file in explorer | Check the path |
| `git add 06-collaboration-challenge/contributors/YOUR-USERNAME.md` | Stages one file | No output | Check path with `git status` |
| `git commit -m "Add YOUR-USERNAME to contributors"` | Commits | `1 file changed` | Configure identity |
| `git push -u origin add-contributor/YOUR-USERNAME` | Pushes to fork | PR link | `403`: check `git remote -v` |

**Backup:** if the network fails, demonstrate demos 1, 3 (up to `log`) and 5, which work locally after the repository exists.
