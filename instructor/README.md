# Instructor Guide (2-Hour Session)

[Student home](../README.md) · [Live demo & speaker notes](demo-and-notes.md)

Everything you need to prepare, run, and wrap up the **120-minute** GitHub 101 workshop.

---

## 120-minute agenda

Installation and GitHub account creation are **pre-work** ([`workshop/00-setup.md`](../workshop/00-setup.md)). Without that, this schedule will not fit.

| Time | Min | Segment | Focus |
|---|---|---|---|
| 0:00 – 0:10 | 10 | Welcome & setup check | Icebreaker, goals, verify `git --version` |
| 0:10 – 0:25 | 15 | Git vs GitHub | Mental model, snapshots, 3 local areas |
| 0:25 – 0:55 | 30 | First repo & push | Create repo, clone, add, commit, push, pull |
| 0:55 – 1:00 | 5 | Break & unblock | Fix sign-in / Git install issues 1-on-1 |
| 1:00 – 1:25 | 25 | Branches, PRs & conflict | Feature branch, PR, merge, conflict demo |
| 1:25 – 1:50 | 25 | Collaboration challenge | Fork → branch → add 1 file → PR → live review |
| 1:50 – 2:00 | 10 | Beyond basics, recap & Q&A | Issues/Pages/Actions, portfolio tip, Q&A |

**Running late?** Protect the **first push** and the **collaboration PR**. Shorten the conflict demo to walkthrough-only if needed.

---

## Pre-workshop checklist

- [ ] Publish this repository as **Public** and replace `INSTRUCTOR-USERNAME` if you want a live URL.
- [ ] Message students 2–3 days ahead to complete [Setup](../workshop/00-setup.md).
- [ ] Protect `main` (require pull requests before merging); do **not** add students as collaborators.
- [ ] Test `github.com` and `git push` on the classroom network (keep a mobile hotspot as backup).
- [ ] Have Python 3 installed locally if you plan to rebuild `CONTRIBUTORS.md`.
- [ ] Enlarge terminal font size and hide notifications/email before projecting.
- [ ] Keep [Option B (browser-only)](../workshop/03-collaboration-challenge.md#option-b-browser-only-backup-if-git-isnt-working) ready as a backup.

---

## Reviewing student pull requests

Before approving a CI workflow run for a first-time contributor, check **Files changed** first.

Confirm each PR has:

1. **Exactly one new file:** `challenge/contributors/USERNAME.md`.
2. File name matches the author's GitHub username.
3. No phone numbers, emails, roll numbers, or secrets.
4. Base branch is `main`.

| Common issue | Quick review comment |
|---|---|
| Edited `CONTRIBUTORS.md` | "Thanks! Please restore `CONTRIBUTORS.md` and add only your own file inside `challenge/contributors/`." |
| Wrong file name | "Please rename your file to match your exact GitHub username and push to the same branch." |
| Private info / secret | Do **not** merge. Ask them to remove it (and revoke/rotate any secret immediately). |

Tip: Leave one live **Request changes** comment so students see how a PR updates automatically.

---

## Rebuild the contributors table

After merging student PRs, run from the repository root:

```bash
git switch main
git pull
git switch -c chore/update-contributors
python3 instructor/build_contributors.py
git add challenge/CONTRIBUTORS.md
git commit -m "Update contributors table"
git push -u origin chore/update-contributors
```

*(On Windows, use `py` instead of `python3`.)*

---

## Resetting for a new batch

Create a fresh copy/template of the repo per batch, or remove old contributor files in a PR and rebuild `CONTRIBUTORS.md`.
