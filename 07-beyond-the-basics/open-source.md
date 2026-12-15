# Releases, Discussions and Open Source

[Module 07](README.md)

## Releases

**What:** a packaged version of a project, based on a Git tag, with notes. **Why:** users get a known version. **Example:** `v1.0.0` of an app. **Learn more:** [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)

## Discussions

**What:** a forum inside a repository. **Why:** questions and ideas that are not yet tasks. **Example:** "How do I run this on Windows?" **Learn more:** [GitHub Discussions](https://docs.github.com/en/discussions)

## Open source

**What:** software whose license lets others use, study, change and share it. A public repository **without** a license is not automatically open source.

**Why contribute:** real code review, practice reading unfamiliar code, and helping people.

**Example:** fixing an unclear installation step in a library you use.

### A sensible workflow

```mermaid
flowchart LR
    A[Pick a project you use] --> B[Read README and CONTRIBUTING]
    B --> C[Find or discuss an issue]
    C --> D[Fork and branch]
    D --> E[Small change and test]
    E --> F[Pull request]
    F --> G[Respond to review]
```

Look for labels such as `good first issue`. Documentation and reproducing bugs are real contributions. Maintainers are often volunteers, so be patient.

**Learn more:** [Contributing to open source](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source)
