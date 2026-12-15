# GitHub Actions

[Module 07](README.md)

**What:** automation that runs when something happens, such as a push or pull request.

**Why:** repeat checks run the same way every time.

**Example:** this repository checks Markdown and links on each pull request: see [the workflow](../.github/workflows/markdown-check.yml).

| Word | Meaning |
|---|---|
| Workflow | The whole automation, written in YAML |
| Job | A set of steps on one machine |
| Step | One command or reusable action |

Never write secrets into workflow files.

**Learn more:** [GitHub Actions](https://docs.github.com/en/actions)
