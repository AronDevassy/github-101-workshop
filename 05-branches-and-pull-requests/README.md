# 05 — Branches and Pull Requests

[Home](../README.md) · Previous: [First repository](../04-first-repository/README.md) · Next: [Collaboration challenge](../06-collaboration-challenge/README.md)

## Learning objectives

- Use a feature branch.
- Open, describe and review a pull request.
- Resolve a simple merge conflict.

## Concept

A team builds a college event website. Student A makes the homepage, Student B registration, Student C contact information. If all edit `main` directly, half-finished work collides. With branches, each works separately and merges after review.

```mermaid
flowchart LR
    M[main] --> A[feature/homepage - Student A]
    M --> B[feature/registration - Student B]
    M --> C[feature/contact - Student C]
    A --> PR[Pull requests and review]
    B --> PR
    C --> PR
    PR --> M2[main updated]
```

Guides: [branch workflow](branch-workflow.md) · [pull requests](pull-requests.md) · [code review](code-review.md) · [merge conflicts](merge-conflicts.md)

## Practical demonstration and commands

In your `github-101-practice` folder:

```bash
git switch main
git pull
git switch -c feature/homepage
echo "# Homepage" > homepage.md
git add homepage.md
git commit -m "Add homepage"
git push -u origin feature/homepage
```

Then open a pull request on GitHub.

## Expected result

The pull request shows `base: main` ← `compare: feature/homepage` and one new file. After merging it is marked **Merged**.

## Common mistakes

- Committing on `main` by accident.
- One huge pull request with unrelated changes.
- Forgetting to `git pull` on `main` after a merge.

## Troubleshooting

| Problem | Fix |
|---|---|
| "There isn't anything to compare" | Check you committed and pushed the branch |
| Committed on `main`, not pushed | `git switch -c feature/homepage` carries the commit to the new branch. Local `main` still has it, so avoid pushing `main` and ask for help tidying it |
| `has no upstream branch` | `git push -u origin BRANCH-NAME` |

## Activity

Open a pull request in your own repository, leave one comment on a changed line, then merge it.

## Completion checklist

- [ ] Branch pushed
- [ ] Pull request with a clear description
- [ ] Reviewed and merged
- [ ] Practised one conflict

## Further learning

- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Pro Git: branching and merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
- [Learn Git Branching](https://learngitbranching.js.org/)
