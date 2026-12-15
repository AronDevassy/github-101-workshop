# Installation

[Module 00](README.md)

Download software only from official sites. Start at the [Git install page](https://git-scm.com/install).

## Git on Windows

1. Download Git for Windows from the [Git install page](https://git-scm.com/install).
2. Run the installer. The defaults are suitable. Keep **Git Credential Manager** selected.
3. Open **Git Bash** from the Start menu and run `git --version`.

## Git on macOS

Run this in Terminal. If Git is missing, macOS offers to install the Command Line Tools:

```bash
git --version
```

With [Homebrew](https://brew.sh/) you can instead run `brew install git`.

## Git on Linux

```bash
# Ubuntu / Debian
sudo apt update
sudo apt install git

# Fedora
sudo dnf install git
```

## VS Code

1. Install from the [VS Code download page](https://code.visualstudio.com/download).
2. Open a project folder with **File → Open Folder**, or run `code .` in the folder. On macOS, first run **Shell Command: Install 'code' command in PATH** from the Command Palette.
3. Open the built-in terminal with **Terminal → New Terminal**.
4. Optional: make VS Code Git's editor:

   ```bash
   git config --global core.editor "code --wait"
   ```

## GitHub account

1. Sign up at [github.com/signup](https://github.com/signup). Do this **before** the workshop.
2. Pick a professional username (see [profile setup](../03-github-profile/profile-setup.md)).
3. Verify your email address.
4. Enable two-factor authentication under **Settings → Password and authentication**, and save the recovery codes.

## Email and privacy

Under **Settings → Emails** you can enable **Keep my email addresses private**. GitHub then shows a `noreply` address, usually like `ID+YOUR-USERNAME@users.noreply.github.com`. Copy the exact value shown to you:

```bash
git config --global user.email "ID+YOUR-USERNAME@users.noreply.github.com"
```

See [setting your commit email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address).

## Signing in from the terminal

Git does **not** accept your GitHub account password for pushes. Use one of these:

| Method | How |
|---|---|
| Browser sign-in (easiest on Windows) | On first push, Git Credential Manager opens your browser |
| GitHub CLI | Install from [cli.github.com](https://cli.github.com/), run `gh auth login`, choose HTTPS and browser |
| SSH keys | Follow [connecting to GitHub](https://docs.github.com/en/get-started/using-github/connecting-to-github). Share only the `.pub` key with GitHub |

macOS and Linux do not always include a browser sign-in helper. If Git asks for a password in the terminal, cancel with Ctrl+C and use the GitHub CLI or SSH.

Never tell anyone your password, token or private key, including the instructor.

## Shared or lab computers

Set your identity for one repository only (run inside it):

```bash
git config user.name "YOUR-NAME"
git config user.email "YOUR-EMAIL"
```

Before you leave: sign out of GitHub in the browser, remove the saved `github.com` entry from the system credential manager (or run `gh auth logout`), and delete your cloned folder once your work is pushed.

## Verify everything

```bash
git --version
git config --list
code --version
```
