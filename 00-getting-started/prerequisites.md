# Prerequisites

[Module 00](README.md)

## What to bring

- A laptop (Windows 10 or later, macOS or Linux) and charger.
- Permission to install software, or Git already installed.
- Internet access and an email inbox you can open.
- A modern web browser.

## Terminal basics

| Terminal | Where | Notes |
|---|---|---|
| Git Bash | Windows, installed with Git | Understands the commands in this workshop. **Recommended on Windows** |
| PowerShell | Windows, built in | Git works, but some file commands behave differently |
| Terminal | macOS and Linux | Ready to use |

| Task | Git Bash, macOS, Linux | PowerShell |
|---|---|---|
| Where am I? | `pwd` | `pwd` |
| List files | `ls -a` | `ls -Force` |
| Enter a folder | `cd my-folder` | `cd my-folder` |
| Go up one level | `cd ..` | `cd ..` |
| Make a folder | `mkdir my-folder` | `mkdir my-folder` |
| Create an empty file | `touch notes.md` | `New-Item notes.md` |

Tips: press **Tab** to complete names, **Up arrow** to repeat a command, and **Ctrl+C** to cancel.

> In Windows PowerShell 5.1, `echo "text" > file.md` saves UTF-16, which can display badly in Git. Create and edit files in VS Code instead.
