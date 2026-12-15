# 07 — Beyond the Basics

[Home](../README.md) · Previous: [Collaboration](../06-collaboration-challenge/README.md) · Next: [Resources](../08-resources/README.md)

## Learning objectives

- Recognise what Issues, Projects, Pages, Actions, Releases and Discussions are for.
- Find a sensible first open-source contribution.

## Concept

GitHub is also where teams plan, discuss, publish and automate.

| Feature | Guide |
|---|---|
| Issues | [github-issues.md](github-issues.md) |
| Projects | [github-projects.md](github-projects.md) |
| Pages | [github-pages.md](github-pages.md) |
| Actions | [github-actions.md](github-actions.md) |
| Releases, Discussions, open source | [open-source.md](open-source.md) |

## Practical demonstration

Open an issue in your `github-101-practice` repository, then close it with a pull request whose description contains `Closes #1` (use your issue's number).

## Commands

```bash
git switch main
git pull
git switch -c docs/add-goals
echo "# Goals" > goals.md
git add goals.md
git commit -m "Add learning goals"
git push -u origin docs/add-goals
```

## Expected result

When the pull request merges into the default branch, the linked issue closes automatically.

## Common mistakes

- Opening an issue without searching for an existing one.
- Commenting "assign me" without reading the contribution guide.
- Opening low-value pull requests just to raise a count.

## Troubleshooting

| Problem | Fix |
|---|---|
| No **Issues** tab (common in forks) | Enable Issues under **Settings → General → Features** |
| Issue did not close | Use `Closes #N` in the description and merge into the default branch |

## Activity

Find a project you use. Read its README and contribution guide, and list one issue you understand.

## Completion checklist

- [ ] Created and closed an issue
- [ ] Can say what Actions and Pages do
- [ ] Read one project's contribution guide

## Further learning

- [GitHub Issues documentation](https://docs.github.com/en/issues)
- [Finding ways to contribute](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github)
