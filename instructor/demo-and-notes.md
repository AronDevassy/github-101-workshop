# Live Demo Script & Speaker Notes

[Instructor guide](README.md) · [Student home](../README.md)

Combined, time-ordered script for the **120-minute** session. Replace `INSTRUCTOR-USERNAME`, `YOUR-NAME`, `YOUR-EMAIL`, and `YOUR-USERNAME`.

---

## 0:00 – 0:15 · Welcome & Setup (15 min)

- **Say:** "Who has a file called `final_v2` or `final_REALLY_final`? Today we replace that with Git and GitHub."
- **Goal:** By the end of 2 hours, everyone will have built their own GitHub Profile README and submitted a real Pull Request to this workshop repository.
- Walk quickly through [Setup](../workshop/00-setup.md): verify Git, VS Code, GitHub account, and configure Git:

```bash
git --version
git config --global user.name "YOUR-NAME"
git config --global user.email "YOUR-EMAIL"
git config --global init.defaultBranch main
git config --list
```

- **Chat check:** "Type `1` if you see your name and email in `git config --list`."

---

## 0:15 – 0:45 · Git vs GitHub, Terminologies & Commands (30 min)

Show [Step 2](../workshop/01-git-basics.md).

- **Git vs GitHub:** "Git is the **camera** on your laptop. GitHub is the **shared album** online."
- **3 areas analogy:** Desk (working directory) → Packing box (staging area) → Sealed box (commit) → Shared shelf (GitHub).
- **Walk through terminologies:** Repo, Commit, Branch, Merge, Remote, Clone, Fork, Pull Request, README.
  - Highlight **Fork vs Clone:** "Fork lives on GitHub under your account. Clone lives on your laptop."
- **Walk through the commands table** so students recognize what they are about to type (`clone`, `status`, `add`, `commit`, `push`, `pull`, `switch -c`, `branch`).
- **Quick chat check:** "If I commit while offline, does it work?" *(Yes!)* "Can my teammate see it yet?" *(No, not until I push!)*

---

## 0:45 – 1:15 · Special Repository: Profile README (30 min)

Show [Step 3](../workshop/02-profile-readme.md).

- **Say:** "GitHub has a secret: if you create a public repo with the **exact same name as your GitHub username**, its `README.md` becomes your profile homepage."
- **Demo live:**
  1. **+ → New repository** → name it `YOUR-USERNAME` → **Public** → check **Add a README file** → **Create repository**.
  2. Clone it locally, open in VS Code (`code .`).
  3. Show basic Markdown syntax (`#`, `##`, `**bold**`, `- lists`, `[links](url)`).
  4. Paste the starter template, customize it, and **save**.
  5. Stage, commit, and push:

```bash
git status
git add README.md
git commit -m "Add profile README"
git push
```

- Refresh `https://github.com/YOUR-USERNAME` to show the live profile README!
- **Chat check:** "Paste your GitHub profile link in the chat once your README is live!"

---

## 1:15 – 1:20 · Break (5 min)

Unblock any Git sign-in (`403` / Credential Manager) issues before the final challenge.

---

## 1:20 – 1:50 · Fork, Branch, Pull Request & Merge (30 min)

Show [Step 4](../workshop/03-collaboration-challenge.md).

- **Analogy:** "You can't write inside the library's book, so you **fork** it, create a branch with your own name, edit your file, and hand it back as a Pull Request."
- **Repeat the two rules:** Clone **your fork**. Add **one file** at `challenge/contributors/YOUR-USERNAME.md`.
- **Guide students through:**
  1. Click **Fork** on the workshop repo.
  2. Clone **their fork**:

```bash
git clone https://github.com/YOUR-USERNAME/github-101-workshop.git
cd github-101-workshop
git remote -v
```

  3. Create a branch with **their own name**:

```bash
git switch -c YOUR-NAME
```

  4. Create `challenge/contributors/YOUR-USERNAME.md`, fill in the template, save.
  5. Stage, commit, push:

```bash
git status
git add challenge/contributors/YOUR-USERNAME.md
git commit -m "Add YOUR-USERNAME to contributors"
git push -u origin YOUR-NAME
```

  6. Click **Compare & pull request** on their fork and submit the PR.
- If a student's local Git fails, point them to the **browser-only backup**.
- **Merge PRs live on screen!** Open the **Pull requests** tab, show **Files changed**, leave one friendly **Request changes** example, and merge clean PRs live.

---

## 1:50 – 2:00 · Recap & Q&A (10 min)

- Mention [CHEATSHEET.md](../CHEATSHEET.md) for commands, error fixes, and next topics (Issues, Pages, Actions).
- **Recap questions:**
  - "What does `git add` do?"
  - "How is a fork different from a clone?"
  - "Why do we create a branch instead of working on `main`?"
- **Takeaway:** "A clean profile README and 1–2 well-documented projects beat 20 empty repositories."
