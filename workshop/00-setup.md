# Pre-work: Setup Before the Workshop

[Home](../README.md) · Next: [Part 1 — Git basics](01-git-basics.md)

Complete this **before** the session so we can spend our full 2 hours hands-on.

## 1. Install Git

Download software only from official sites:

- **Windows:** Download from [git-scm.com/install](https://git-scm.com/install). Keep defaults and make sure **Git Credential Manager** stays selected. Use **Git Bash** for this workshop.
- **macOS:** Run `git --version` in Terminal (macOS will offer to install Command Line Tools), or run `brew install git`.
- **Linux:**
  - Ubuntu / Debian: `sudo apt update && sudo apt install git`
  - Fedora: `sudo dnf install git`

Verify your installation:

```bash
git --version
```

## 2. Install VS Code

1. Download from [code.visualstudio.com](https://code.visualstudio.com/download).
2. Open any folder with **File → Open Folder** (or `code .` in the terminal).
3. Open the built-in terminal via **Terminal → New Terminal**.

## 3. Create a GitHub account

1. Sign up at [github.com/signup](https://github.com/signup) and **verify your email**.
2. Pick a simple, professional username (you can use this for placements and portfolios).
3. Turn on **Keep my email addresses private** under **Settings → Emails**, and copy your `noreply` email address (it looks like `ID+YOUR-USERNAME@users.noreply.github.com`).

## 4. Configure Git

Run these commands once in your terminal (replace the placeholders):

```bash
git config --global user.name "YOUR-NAME"
git config --global user.email "YOUR-EMAIL"
git config --global init.defaultBranch main
```

Check your config:

```bash
git config --list
```

## 5. Signing in from the terminal

Git does **not** accept your GitHub account password when pushing:

- **Windows (easiest):** Git Credential Manager opens a browser window on your first push.
- **GitHub CLI (all platforms):** Install from [cli.github.com](https://cli.github.com/) and run `gh auth login`.
- **SSH keys:** Follow [GitHub's SSH guide](https://docs.github.com/en/get-started/using-github/connecting-to-github) (upload only the `.pub` file).

> **Safety reminder:** Never share or commit passwords, access tokens, API keys, or private SSH keys. On a lab/shared computer, use `git config` without `--global`, sign out of the browser, and remove your saved credentials when done.

