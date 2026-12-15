# Troubleshooting

[Module 09](README.md)

Read the whole message, then run `git status`.

| Message or symptom | Likely cause | Fix |
|---|---|---|
| `git: command not found` | Git missing or terminal not restarted | [Install](../00-getting-started/installation.md), reopen terminal |
| `fatal: not a git repository` | Wrong folder | `cd` into the project |
| `Author identity unknown` | No name or email | Run the `git config` commands |
| `src refspec main does not match any` | No commit yet, or branch has another name | Commit; check `git branch` |
| `remote origin already exists` | Remote already set | `git remote set-url origin <repository-url>` |
| `Password authentication is not supported` | Account password used | See [authentication](../00-getting-started/installation.md#signing-in-from-the-terminal) |
| `Permission denied` or `403` | Not your repository, or wrong account | Check `git remote -v` and the signed-in account |
| `Permission denied (publickey)` | SSH key not set up | Add your public key, or use HTTPS |
| `[rejected] ... fetch first` or `non-fast-forward` | Remote has commits you lack | `git pull --no-rebase`, resolve, then `git push` |
| `refusing to merge unrelated histories` | Separate README created on both sides | For a brand new repository, clone it and copy your files in |
| `Your local changes would be overwritten` | Uncommitted edits | Commit them first |
| `CONFLICT (content)` | Same lines changed | [Resolve it](../05-branches-and-pull-requests/merge-conflicts.md) |

**Never** fix a rejected push with `--force` on a shared branch.

When asking for help, share the command and error text, **not** tokens or passwords.
