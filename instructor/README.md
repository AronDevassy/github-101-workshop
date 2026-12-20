# Instructor Guide (2-Hour Session)

[Student home](../README.md) · [Live demo & speaker notes](demo-and-notes.md)

Everything you need to prepare, run, and wrap up the **120-minute** GitHub 101 workshop.

---

## 120-minute agenda

| Time | Min | Segment | Guide |
|---|---|---|---|
| 0:00 – 0:15 | 15 | Welcome & Setup walkthrough | [Step 1: Setup](../workshop/00-setup.md) |
| 0:15 – 0:45 | 30 | Git vs GitHub, terminologies & core commands | [Step 2: Git Basics](../workshop/01-git-basics.md) |
| 0:45 – 1:15 | 30 | Special repo (`YOUR-USERNAME` Profile README) + Markdown syntax | [Step 3: Profile README](../workshop/02-profile-readme.md) |
| 1:15 – 1:20 | 5 | Break & unblock sign-in issues | — |
| 1:20 – 1:50 | 30 | Fork → branch (`your-name`) → edit file → PR → live merge | [Step 4: Collaboration Challenge](../workshop/03-collaboration-challenge.md) |
| 1:50 – 2:00 | 10 | Recap, next steps & Q&A | [Cheat Sheet](../CHEATSHEET.md) |

---

## Pre-workshop checklist

- [ ] Publish this repository as **Public** and ensure forking is enabled.
- [ ] Message students 2–3 days ahead to complete [Setup](../workshop/00-setup.md) (so 0:00–0:15 stays a quick verification).
- [ ] Protect `main` under **Settings → Branches** (require pull requests before merging); do **not** add students as collaborators.
- [ ] Test your own Git/GitHub login and keep browser zoom at **125%** and terminal/VS Code at **140–150%**.
- [ ] Have Python 3 installed locally to rebuild `challenge/CONTRIBUTORS.md`.
- [ ] Keep [browser-only backup](../workshop/03-collaboration-challenge.md#backup-browser-only-route-if-git-fails-locally) ready for anyone with local Git issues.

---

## Reviewing & merging student pull requests

Confirm each PR has:

1. **Exactly one new file:** `challenge/contributors/USERNAME.md`.
2. A branch named after the student (e.g., `rahul-sharma`).
3. File name matches the author's GitHub username.
4. No phone numbers, personal emails, roll numbers, or secrets.
5. Base branch is `main`.

| Common issue | Quick review comment |
|---|---|
| Edited `CONTRIBUTORS.md` | "Thanks! Please restore `CONTRIBUTORS.md` and add only your own file inside `challenge/contributors/`." |
| Wrong file name | "Please rename your file to match your exact GitHub username and push to the same branch." |
| Private info / secret | Do **not** merge. Ask them to remove it (and revoke/rotate any secret immediately). |

Tip: Leave one live **Request changes** comment so students see how pushing a fix updates the same PR automatically.

---

## Rebuild the contributors table

After merging student PRs, run from the repository root:

```bash
git switch main
git pull
python3 instructor/build_contributors.py
git add challenge/CONTRIBUTORS.md
git commit -m "Update contributors table"
git push
```

*(On Windows, use `py` or `python` instead of `python3`.)*

---

## Resetting for a new batch

Create a fresh copy/template of the repo per batch, or remove old contributor files in a PR and rebuild `CONTRIBUTORS.md`.
