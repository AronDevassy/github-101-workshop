# Beginner Challenges

[Module 09](README.md)

## 1. Create a repository

**Objective:** Start a local repository.

**Instructions:** Make a folder `challenge-lab` outside any other repository and initialise it.

**Expected result:** Git reports an empty repository.

**Completion criteria:** `git status` works.

**Hint:** One command after `cd`.

<details>
<summary>Solution (try first)</summary>

```bash
mkdir challenge-lab
cd challenge-lab
git init
```

</details>

## 2. Add a README

**Objective:** Record your first file.

**Instructions:** Create `README.md` describing the lab, then commit it.

**Expected result:** One commit exists.

**Completion criteria:** `git log --oneline` shows one line.

**Hint:** Stage before you commit.

<details>
<summary>Solution (try first)</summary>

```bash
echo "# Challenge Lab" > README.md
git add README.md
git commit -m "Add README"
```

</details>

## 3. Make three commits

**Objective:** Practise small commits.

**Instructions:** Create `notes.md` and improve it in two separate steps, committing each time.

**Expected result:** Three or more commits in total.

**Completion criteria:** Each message describes its change.

**Hint:** Add, commit, repeat.

<details>
<summary>Solution (try first)</summary>

```bash
echo "Git notes" > notes.md
git add notes.md
git commit -m "Add notes"
echo "status shows changes" >> notes.md
git commit -am "Explain status"
```

</details>

## 4. Push to GitHub

**Objective:** Publish the lab.

**Instructions:** Create an **empty** repository `challenge-lab` on GitHub and push `main`.

**Expected result:** Files appear on GitHub.

**Completion criteria:** `git status` says up to date with `origin/main`.

**Hint:** Add a remote first.

<details>
<summary>Solution (try first)</summary>

```bash
git remote add origin https://github.com/YOUR-USERNAME/challenge-lab.git
git push -u origin main
```

</details>

## 5. Create a feature branch

**Objective:** Work away from `main`.

**Instructions:** Create `feature/goals`, add `goals.md` and commit.

**Expected result:** The commit exists only on the branch.

**Completion criteria:** `git branch` shows the asterisk on your branch.

**Hint:** `switch` has a create option.

<details>
<summary>Solution (try first)</summary>

```bash
git switch -c feature/goals
echo "Learn Git" > goals.md
git add goals.md
git commit -m "Add goals"
```

</details>

## 6. Update a file and merge

**Objective:** Bring branch work into `main`.

**Instructions:** On the branch, update `README.md` and commit. Merge into `main` and push.

**Expected result:** `main` contains both changes.

**Completion criteria:** The branch is deleted and `main` is pushed.

**Hint:** Switch to the receiving branch before merging.

<details>
<summary>Solution (try first)</summary>

```bash
echo "See goals.md" >> README.md
git commit -am "Link goals"
git switch main
git merge feature/goals
git push
git branch -d feature/goals
```

</details>
