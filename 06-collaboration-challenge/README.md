# 06 — Collaboration Challenge: Awesome BTech Students

[Home](../README.md) · Previous: [Branches and PRs](../05-branches-and-pull-requests/README.md) · Next: [Beyond the basics](../07-beyond-the-basics/README.md)

## Learning objectives

- Fork a repository you cannot write to.
- Contribute on a branch through a pull request.
- Respond to review and keep your fork up to date.

## Concept

You do not have write access to your instructor's repository, and you do not need it. You change **your fork**, then ask the maintainer to accept your change.

```mermaid
flowchart LR
    U[(Instructor repo: upstream)] -- 1. Fork --> F[(Your fork: origin)]
    F -- 2. Clone --> L[Your laptop]
    L -- 3. Branch and commit --> L
    L -- 4. Push --> F
    F -- 5. Pull request --> U
    U -- 6. Review and merge --> U
```

Many people work at once without conflicts because **each person adds one new file**:

```mermaid
flowchart TB
    A[Asha adds contributors/asha.md] --> M[(Instructor main)]
    B[Ravi adds contributors/ravi.md] --> M
    C[Meera adds contributors/meera.md] --> M
    M --> T[Maintainer rebuilds CONTRIBUTORS.md]
```

## Practical demonstration

Your instructor demonstrates one pull request, then you follow [instructions.md](instructions.md).

## Commands

```bash
git clone https://github.com/YOUR-USERNAME/github-101-workshop.git
cd github-101-workshop
git switch -c add-contributor/YOUR-USERNAME
# create 06-collaboration-challenge/contributors/YOUR-USERNAME.md
git add 06-collaboration-challenge/contributors/YOUR-USERNAME.md
git commit -m "Add YOUR-USERNAME to contributors"
git push -u origin add-contributor/YOUR-USERNAME
```

## Expected result

A pull request with **exactly one new file**. After merge, you appear in [CONTRIBUTORS.md](CONTRIBUTORS.md) once the maintainer rebuilds the table.

## Common mistakes

- Cloning the instructor's repository instead of your fork.
- Editing `CONTRIBUTORS.md` or another person's file.
- Keeping `YOUR-USERNAME` in the file name.

## Troubleshooting

| Problem | Fix |
|---|---|
| `403` or "permission denied" on push | `git remote -v` must show your username. Fix with `git remote set-url origin https://github.com/YOUR-USERNAME/github-101-workshop.git` |
| Wrong account is used | Remove the saved `github.com` credential and sign in again |
| Checks waiting for approval | Normal for first-time contributors; the maintainer approves the run |

## Privacy

This repository is public. A **preferred display name** is fine. Do not include phone numbers, email addresses or roll numbers. Taking part with your real name is optional.

## Activity

Contribute, then review one classmate's pull request with a kind, specific comment.

## Completion checklist

- [ ] Forked and cloned my fork
- [ ] Added one file on a branch
- [ ] Opened a pull request
- [ ] Reviewed one other pull request

## Further learning

- [Contributing to a project (GitHub Docs)](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)
- [Pro Git: contributing on GitHub](https://git-scm.com/book/en/v2/GitHub-Contributing-to-a-Project)
