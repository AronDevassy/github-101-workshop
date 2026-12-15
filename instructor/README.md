# Instructor Guide

[Student home](../README.md)

| Document | Use it for |
|---|---|
| [Preparation checklist](preparation-checklist.md) | The week before |
| [Workshop agenda](workshop-agenda.md) | The 180-minute plan |
| [Speaker notes](speaker-notes.md) | What to say |
| [Live demo script](live-demo-script.md) | What to type |
| [Assessment rubric](assessment-rubric.md) | Informal completion |

This folder is visible to anyone who can see the repository. Keep private notes and student records elsewhere.

## Reviewing and merging student pull requests

**Before approving a workflow run** for a first-time contributor, open **Files changed**. The checks run code from the pull request, so do not approve a run that touches `.github/` or `instructor/` without reading it.

For each contribution, confirm:

1. Exactly **one new file**: `06-collaboration-challenge/contributors/USERNAME.md`.
2. The file name matches the author's username.
3. No phone numbers, emails, roll numbers or secrets.
4. Content is respectful and fields are filled in.
5. Base branch is `main`.

Then **Approve** and **Merge pull request** (a merge commit or squash, as you prefer).

| Problem | Comment to post |
|---|---|
| Edited `CONTRIBUTORS.md` | "Thanks! Please restore that file and add only your own file under `contributors/`." |
| Wrong file name | "Please rename the file to your GitHub username, then push to the same branch." |
| Private information | Ask them to remove it, and see [SECURITY.md](../SECURITY.md): history still holds it, so do not merge |

Demonstrate one review with "Request changes" so students see the loop.

## Rebuild the contributors table

Requires Python 3. Run from the repository root after merging:

```bash
git switch main
git pull
git switch -c chore/update-contributors
python3 instructor/build_contributors.py
git add 06-collaboration-challenge/CONTRIBUTORS.md
git commit -m "Update contributors table"
git push -u origin chore/update-contributors
```

Open and merge that pull request. On Windows use `py` in place of `python3`. Files with problems are listed and left out of the table.

## Challenge solutions

Student solutions are in collapsible sections of the [practice challenges](../09-practice-challenges/README.md).

## Resetting for a new batch

Create a new copy of the repository for each batch, or remove the old contributor files through a reviewed pull request and rebuild the table.
