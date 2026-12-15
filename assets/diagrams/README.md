# Diagrams for slides and handouts

GitHub renders these Mermaid diagrams directly. No screenshots are included, because GitHub's interface changes often.

## Git workflow

```mermaid
sequenceDiagram
    participant W as Working directory
    participant S as Staging area
    participant L as Local repository
    participant R as GitHub
    W->>S: git add
    S->>L: git commit
    L->>R: git push
    R->>W: git pull
```

## Branching and merging

```mermaid
gitGraph
    commit
    branch feature/about-me
    commit
    checkout main
    commit
    merge feature/about-me
```

## Fork and pull request

```mermaid
flowchart LR
    U[(Upstream)] -- fork --> F[(Your fork)]
    F -- clone --> L[Laptop]
    L -- push --> F
    F -- pull request --> U
```

## Several developers

```mermaid
sequenceDiagram
    participant A as Asha
    participant G as Shared repository
    participant B as Ravi
    A->>G: Pull request: homepage
    B->>G: Pull request: registration
    B->>G: Review of homepage
    G->>G: Merge homepage
    A->>G: Review of registration
    G->>G: Merge registration
    G->>A: git pull
    G->>B: git pull
```
