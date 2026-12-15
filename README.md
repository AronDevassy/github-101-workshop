# GitHub 101

## From Zero to Your First Contribution

A practical Git and GitHub learning journey for engineering students.

![Beginner Friendly](https://img.shields.io/badge/Beginner-Friendly-brightgreen)
![Hands-on Workshop](https://img.shields.io/badge/Hands--on-Workshop-blue)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)
![Open Source](https://img.shields.io/badge/Open-Source-orange)

## Welcome

This repository is a 3-hour, hands-on workshop and a handbook you can return to afterwards. You will install Git, save your work as commits, publish it to GitHub, and contribute to a shared project through a pull request.

**Who it is for:** 2nd and 3rd year BTech Computer Science students, and anyone starting out.

**Do you need experience?** No. If you can create a folder and save a file, you can start. If you already use GitHub, try the [intermediate challenges](09-practice-challenges/intermediate-challenges.md).

**You will learn to:**

- Explain version control, and the difference between Git and GitHub.
- Commit, branch, merge and push.
- Fork a repository, open a pull request and review one.
- Write a useful README and present your work honestly.

## Learning roadmap

```mermaid
flowchart TD
    A([Start]) --> B[Understand Git]
    B --> C[Configure Git]
    C --> D[Create Repository]
    D --> E[Commit Changes]
    E --> F[Push to GitHub]
    F --> G[Create Branch]
    G --> H[Submit Pull Request]
    H --> I[Collaborate]
    I --> J([First Contribution])
```

## Workshop navigation

| Module | What you do |
|---|---|
| [00 — Getting started](00-getting-started/README.md) | Install tools, create your account |
| [01 — Git fundamentals](01-git-fundamentals/README.md) | Learn the ideas and vocabulary |
| [02 — Git commands](02-git-commands/README.md) | Practise the commands |
| [03 — GitHub profile](03-github-profile/README.md) | Build an honest developer profile |
| [04 — First repository](04-first-repository/README.md) | Create and push a project |
| [05 — Branches and pull requests](05-branches-and-pull-requests/README.md) | Work like a team |
| [06 — Collaboration challenge](06-collaboration-challenge/README.md) | **Make your first contribution** |
| [07 — Beyond the basics](07-beyond-the-basics/README.md) | Issues, Projects, Pages, Actions, open source |
| [08 — Resources](08-resources/README.md) | Keep learning |
| [09 — Practice challenges](09-practice-challenges/README.md) | Test yourself |

Teaching this workshop? Start at the [instructor guide](instructor/README.md).

## Quick start

1. [Install Git](00-getting-started/installation.md) and check it:

   ```bash
   git --version
   ```

2. [Create a GitHub account](https://github.com/signup) and verify your email address.
3. Tell Git who you are (replace the placeholder values):

   ```bash
   git config --global user.name "YOUR-NAME"
   git config --global user.email "YOUR-EMAIL"
   git config --global init.defaultBranch main
   ```

4. Open [Module 00](00-getting-started/README.md) and follow the modules in order.

> **Placeholders used in this repository:** replace `YOUR-NAME`, `YOUR-EMAIL`, `YOUR-USERNAME` (your GitHub username) and `INSTRUCTOR-USERNAME` (your instructor's GitHub username). Never type them literally.
>
> **Never share** passwords, access tokens or private SSH keys, and never commit them.

## Completion checklist

To tick these, copy the list into a GitHub issue or your own notes.

- [ ] Git installed
- [ ] GitHub account created
- [ ] Git configured
- [ ] First repository created
- [ ] First commit made
- [ ] First push completed
- [ ] Feature branch created
- [ ] Pull request submitted
- [ ] Collaboration challenge completed

## Keep going

Your first pull request is a beginning. Keep one or two projects alive, write READMEs that help a stranger, and contribute where you can help. A few well-explained projects say more about you than a wall of empty repositories.

---

[Contributing](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) · [MIT License](LICENSE)
