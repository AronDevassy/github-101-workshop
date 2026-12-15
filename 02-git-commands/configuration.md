# Configuration

[Module 02](README.md)

## `git config`

- **What:** reads and writes Git settings.
- **When:** once per computer, or per repository.
- **Syntax:** `git config [--global] KEY "VALUE"`

```bash
git config --global user.name "YOUR-NAME"
git config --global user.email "YOUR-EMAIL"
git config --global init.defaultBranch main
git config user.name
```

**Expected result:** the setting commands print nothing. The last prints your name.

| Level | Applies to | Priority |
|---|---|---|
| `--system` | All users on the computer | Lowest |
| `--global` | Your user account | Middle |
| `--local` (default inside a repo) | One repository | Highest |

To see where each value comes from: `git config --list --show-origin`.
