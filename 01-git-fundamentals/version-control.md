# Version Control

[Module 01](README.md)

A **version control system** records changes to files over time.

## Life without it

```text
project.zip
project_final.zip
project_final_v2.zip
project_final_REALLY_final.zip
```

| Problem | How version control helps |
|---|---|
| "What changed?" | Each commit records the changes, author, time and message |
| "It worked yesterday" | Inspect or restore an earlier version |
| "We overwrote each other" | Changes are combined, and conflicts are flagged |
| "I want to experiment" | Branches keep experiments separate |
| "My laptop died" | A pushed remote holds a copy of committed, pushed work |

## Centralized vs distributed

| | Centralized (for example Subversion) | Distributed (for example Git) |
|---|---|---|
| History | Mainly on one central server | A normal clone has the full history |
| Offline work | Limited | Commit, branch and view history offline |
| Sharing | Commit goes to the server | Commit locally, then push |

```mermaid
flowchart TB
    subgraph Distributed
      H[(GitHub)]
      A[Asha: full clone] <--> H
      B[Ravi: full clone] <--> H
    end
```
