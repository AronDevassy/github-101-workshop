# Branch Workflow

[Module 05](README.md)

```mermaid
gitGraph
    commit id: "Start site"
    branch feature/homepage
    commit id: "Add homepage"
    checkout main
    branch feature/registration
    commit id: "Add form"
    checkout main
    merge feature/homepage
    merge feature/registration
```

1. **Update main:** `git switch main`, then `git pull`.
2. **Branch:** `git switch -c feature/homepage`.
3. **Work and commit:** `git add .`, then `git commit -m "Add homepage"`.
4. **Publish:** `git push -u origin feature/homepage`.
5. **Open a pull request** and respond to review. New commits pushed to the branch appear in it.
6. **After merging:**

   ```bash
   git switch main
   git pull
   git branch -d feature/homepage
   ```

If the pull request was **squash merged**, `-d` may refuse because the commit IDs differ. Confirm the work is on `main` before forcing deletion with `-D`.

## Naming

| Type | Example |
|---|---|
| Feature | `feature/homepage` |
| Fix | `fix/broken-link` |
| Documentation | `docs/setup-steps` |
