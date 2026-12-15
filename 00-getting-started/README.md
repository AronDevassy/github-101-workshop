# 00 — Getting Started

[Home](../README.md) · Next: [Git fundamentals](../01-git-fundamentals/README.md)

## Learning objectives

- Install Git and VS Code.
- Create and secure a GitHub account.
- Run basic terminal commands.
- Configure your Git identity.

## Concept

**Git** is a program on your computer that records the history of your files. **GitHub** is a website that hosts Git repositories so you can share and collaborate. You need both, and they are set up separately.

A **terminal** is a window where you type commands. See [prerequisites](prerequisites.md) for the basics and [installation](installation.md) for setup on each operating system.

## Practical demonstration

```bash
git --version
git config --global user.name "YOUR-NAME"
git config --global user.email "YOUR-EMAIL"
git config --global init.defaultBranch main
git config --list
```

| Command | What it does |
|---|---|
| `git --version` | Confirms Git is installed |
| `git config --global user.name` | Sets the name recorded in your commits |
| `git config --global user.email` | Sets the email recorded in your commits |
| `git config --global init.defaultBranch main` | Names the first branch of new repositories `main` |
| `git config --list` | Shows your settings |

Use an email that is added to your GitHub account, or your GitHub `noreply` address if you want privacy (see [installation](installation.md#email-and-privacy)). Commit emails are visible in public repositories.

## Expected result

```text
$ git --version
git version 2.x.x

$ git config --list
user.name=YOUR-NAME
user.email=YOUR-EMAIL
init.defaultbranch=main
```

Your version number and extra settings will differ. If `git config --list` opens a pager, press `q` to leave it.

## Common mistakes

- Typing the `$` shown in examples. It is only the prompt.
- Leaving out quotes around a name that has spaces.
- Thinking `git config` signs you in to GitHub. It only labels commits.

## Troubleshooting

| Problem | Fix |
|---|---|
| `git: command not found` or "not recognized" | Install Git, then close and reopen the terminal |
| Wrong name or email | Run the `git config` command again; it overwrites |
| Shared lab computer | Do not use `--global`; see [installation](installation.md#shared-or-lab-computers) |

## Activity

Create a folder from the terminal, move into it, and print its location:

```bash
mkdir git-warmup
cd git-warmup
pwd
```

## Completion checklist

- [ ] `git --version` prints a version
- [ ] VS Code opens
- [ ] GitHub account created and email verified
- [ ] Two-factor authentication set up
- [ ] Name, email and default branch configured

## Further learning

- [Set up Git (GitHub Docs)](https://docs.github.com/en/get-started/git-basics/set-up-git)
- [Pro Git: first-time setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)
