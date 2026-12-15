# Pull Requests

[Module 05](README.md)

A pull request (PR) asks maintainers to review and merge changes from one branch into another.

## Open one

1. Push your branch.
2. On GitHub choose **Compare & pull request**, or **Pull requests → New pull request**.
3. Check **base** (where changes go) and **compare** (your work).
4. Write a title and description, then **Create pull request**.

## A useful description

```markdown
## What changed?
Added the homepage with event name, date and venue.

## Why?
Visitors need the basic details first.

## Testing
Previewed the Markdown; all links open.
```

Weak title: `changes`. Better: `Add event details to homepage`.

## Merging

| Option | Result |
|---|---|
| Merge commit | Keeps all commits and adds a merge commit |
| Squash and merge | Combines the PR into one commit |
| Rebase and merge | Replays commits without a merge commit |

Beginners can use **Create a merge commit**.
