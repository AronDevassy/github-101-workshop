# 04 — Create Your First Repository

[Home](../README.md) · Previous: [Profile](../03-github-profile/README.md) · Next: [Branches and PRs](../05-branches-and-pull-requests/README.md)

## Learning objectives

- Create `github-101-practice` on GitHub and locally.
- Stage, commit and push three files.
- Explain local vs remote.

## Concept

The **local** repository is on your computer. The **remote** is on GitHub. They change independently until you push or pull.

## Practical demonstration and commands

Follow [first-project.md](first-project.md). Compare your work with the [demo project](demo-project/README.md).

```text
github-101-practice/
├── README.md
├── about-me.md
└── skills.md
```

## Expected result

All three files are visible on GitHub and `git status` reports:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## Common mistakes

- Adding a README on GitHub **and** running `git init` locally. The histories differ and the push is rejected.
- Running commands outside the project folder.

## Troubleshooting

See [troubleshooting](../09-practice-challenges/troubleshooting.md), especially rejected pushes and sign-in errors.

## Activity

Edit `skills.md` on GitHub, commit there, then run `git pull` locally and open the file.

## Completion checklist

- [ ] Repository exists on GitHub
- [ ] Three files committed
- [ ] Push succeeded
- [ ] Pulled a change made on GitHub

## Further learning

- [Hello World (GitHub Docs)](https://docs.github.com/en/get-started/using-github/hello-world)
- [About remote repositories](https://docs.github.com/en/get-started/git-basics/about-remote-repositories)
