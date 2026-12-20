# Live Demo Script & Speaker Notes

[Instructor guide](README.md) · [Student home](../README.md)

Combined, time-ordered script for the **120-minute** session. Replace `INSTRUCTOR-USERNAME`, `YOUR-NAME`, `YOUR-EMAIL`, and `COMMIT-ID`.

---

## 0:00 – 0:10 · Welcome & Setup Check (10 min)

- **Say:** "Who has a file called `final_v2` or `final_REALLY_final`? Today we replace that with what real engineering teams use every day."
- **Goal:** By the end of 2 hours, everyone will have pushed their own repo, merged a PR, and submitted a PR to a shared repo.
- **Quick check:** Ask everyone to run `git --version` and pair students who hit issues with neighbors who are ready.

---

## 0:10 – 0:25 · Git vs GitHub & Mental Model (15 min)

- **Say:** "Git is the **camera** that takes snapshots on your laptop. GitHub is the **shared album** online."
- **3 areas analogy:** Desk (working directory) → Packing box (staging area) → Sealed, labelled box (commit).
- **Quick check questions:**
  - "Can I commit with no internet?" *(Yes — commits are local.)*
  - "When I commit, can my teammate see it?" *(Not until I push.)*

---

## 0:25 – 0:55 · First Repository & Push (30 min)

### Demo 1: Configure Git

```bash
git --version
git config --global user.name "YOUR-NAME"
git config --global user.email "YOUR-EMAIL"
git config --global init.defaultBranch main
git config --list
```

### Demo 2: Create a repo on GitHub

Create a **Public** repo with **Add a README file** checked. *(Students name theirs `github-101-practice`.)*

### Demo 3: Clone, commit, push, pull

```bash
git clone https://github.com/INSTRUCTOR-USERNAME/github-101-practice.git
cd github-101-practice
git status
echo "# About me" > about-me.md
git status
git add about-me.md
git status
git commit -m "Add about-me page"
git log --oneline
git push
```

- Pause after each `git status` and ask: "What changed?"
- Refresh GitHub to show `about-me.md`.
- Edit `README.md` directly in the browser, commit, then run `git pull` to show syncing back down.

---

## 0:55 – 1:00 · Break (5 min)

Walk the room and unblock any Git sign-in (`403` / browser auth) issues before moving on.

---

## 1:00 – 1:25 · Branches, Pull Requests & Conflicts (25 min)

- **Say:** "A branch is a safe space to experiment without breaking `main`. A pull request is a conversation: *here is my change, please review it.*"

### Demo 4: Branch and PR

```bash
git switch -c feature/skills
echo "# Skills" > skills.md
git add skills.md
git commit -m "Add skills file"
git push -u origin feature/skills
```

On GitHub: **Compare & pull request** → review **Files changed** → **Merge pull request**. Then:

```bash
git switch main
git pull
git branch -d feature/skills
```

### Demo 5: Merge conflict (throwaway folder outside any repo)

```bash
mkdir conflict-demo
cd conflict-demo
git init
echo "Event date: TBA" > README.md
git add README.md
git commit -m "Add date placeholder"
git switch -c feature/date-a
echo "Event date: 10 March" > README.md
git commit -am "Set date to 10 March"
git switch main
git switch -c feature/date-b
echo "Event date: 12 March" > README.md
git commit -am "Set date to 12 March"
git switch main
git merge feature/date-a
git merge feature/date-b
```

Show the `<<<<<<<`, `=======`, `>>>>>>>` markers in VS Code. Emphasize: *"Git didn't break — it's asking humans to decide."* Remove markers, `git add README.md`, `git commit`.

---

## 1:25 – 1:50 · Collaboration Challenge (25 min)

- **Say:** "You cannot write to my repository, so you **fork** it, make a branch, and send a Pull Request."
- **Analogy:** Photocopying a page from a library book to suggest an edit.
- **Repeat the two rules:** Clone **your fork**. Add **one file** inside `challenge/contributors/`.
- Have a volunteer or run [Part 3](../workshop/03-collaboration-challenge.md) live, then project the **Pull requests** tab and merge several PRs live.
- If someone hits a local Git issue, direct them to **Option B (browser only)**.

---

## 1:50 – 2:00 · Wrap-up & Q&A (10 min)

- Briefly mention what's next from [CHEATSHEET.md](../CHEATSHEET.md): Profile README, Issues, GitHub Pages, Actions, Projects.
- **Recap questions:**
  - "What does `git add` do?"
  - "What is the difference between a fork and a clone?"
  - "Who resolves a merge conflict?"
- **Takeaway:** "One clean project with a clear README beats 20 empty repositories."

