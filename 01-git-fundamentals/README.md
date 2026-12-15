# 01 — Git Fundamentals

[Home](../README.md) · Previous: [Getting started](../00-getting-started/README.md) · Next: [Git commands](../02-git-commands/README.md)

## Learning objectives

- Explain the problem version control solves.
- Tell Git and GitHub apart.
- Describe the working directory, staging area, local repository and remote.

## Concept

**Think of a video game with save points.** You play (edit files), choose what matters (stage), and create a save point with a label (commit). You can look back at any save point. GitHub is the online copy of your saves that teammates can also use.

Read next: [version control](version-control.md), [Git vs GitHub](git-vs-github.md), [terminology](essential-terminology.md).

```mermaid
flowchart LR
    W[Working directory] -- git add --> S[Staging area]
    S -- git commit --> L[Local repository]
    L -- git push --> R[(Remote on GitHub)]
    R -- git fetch --> L
    R -- git pull --> W
```

## Practical demonstration and commands

```bash
mkdir concept-demo
cd concept-demo
git init
echo "Hello, Git" > hello.txt
git status
git add hello.txt
git status
git commit -m "Add greeting"
git log --oneline
```

## Expected result

`hello.txt` is first listed as **untracked**, then under **Changes to be committed**. The log then shows one line, similar to:

```text
a1b2c3d (HEAD -> main) Add greeting
```

The letters and numbers will be different for you.

## Common mistakes

- Saying "Git" when you mean "GitHub".
- Expecting a commit to upload anything. Commits are local until you push.
- Forgetting to save the file in your editor before `git add`.

## Troubleshooting

| Message | Meaning and fix |
|---|---|
| `fatal: not a git repository` | You are in the wrong folder, or have not run `git init` |
| `Author identity unknown` | Configure [name and email](../00-getting-started/README.md) |
| Branch shows `master` | Run `git branch -m main` |

## Activity

With a partner, explain "staging area" using an analogy of your own.

## Completion checklist

- [ ] I can explain Git vs GitHub in two sentences
- [ ] I can name the three local areas
- [ ] I made a local commit

## Further learning

- [Pro Git: About version control](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
- [Pro Git: What is Git?](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F)
