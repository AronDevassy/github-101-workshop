# 02 — Git Commands

[Home](../README.md) · Previous: [Fundamentals](../01-git-fundamentals/README.md) · Next: [GitHub profile](../03-github-profile/README.md)

## Learning objectives

- Configure Git, create a repository and commit.
- Read status and history.
- Branch, sync with a remote and undo safely.

## Concept

Most daily work is one loop: **edit → status → add → commit → push**. When unsure, run `git status`. It usually suggests the next step.

Work through in order:

1. [Configuration](configuration.md)
2. [Basic workflow](basic-workflow.md)
3. [Branching](branching.md)
4. [Remote repositories](remote-repositories.md)
5. [Undoing changes](undoing-changes.md)
6. [Cheat sheet](command-cheatsheet.md)

## Practical demonstration and commands

```bash
mkdir my-first-project
cd my-first-project
git init
echo "# My First Project" > README.md
git status
git add README.md
git commit -m "Initial commit"
git log --oneline
```

## Expected result

```text
[main (root-commit) a1b2c3d] Initial commit
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
```

## Common mistakes

- Running `git init` in your home folder or Desktop.
- Using `git add .` without checking `git status` first.
- Messages such as `update` or `asdf`. Write what changed: `Add contact section`.

## Troubleshooting

| Problem | Fix |
|---|---|
| `nothing to commit` | Save your file, or you already committed it |
| Editor opened during commit | Write a message, save and close. In Vim: press Esc, type `:wq`, press Enter |
| Stuck in `git log` | Press `q` |

## Activity

Make two more commits to `my-first-project`, then run `git log --oneline`.

## Completion checklist

- [ ] Three commits with clear messages
- [ ] Created and switched a branch
- [ ] Can explain `restore`, `revert` and `reset`

## Further learning

- [Git reference](https://git-scm.com/docs)
- [Pro Git: Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)
