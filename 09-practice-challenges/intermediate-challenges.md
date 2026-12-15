# Intermediate Challenges

[Module 09](README.md)

Challenges 1–3 and 5–6 need a partner: one person creates a public repository `challenge-pair` with a README, and the other contributes. Then swap.

## 1. Fork a repository

**Objective:** Get your own copy.

**Instructions:** Fork your partner's `challenge-pair`.

**Expected result:** The fork is under your account.

**Completion criteria:** The page says it was forked from your partner.

**Hint:** Look near the top right.

<details>
<summary>Solution (try first)</summary>

Open the partner's repository, click **Fork**, then **Create fork**.

</details>

## 2. Clone a fork

**Objective:** Work locally.

**Instructions:** Clone the fork and add an `upstream` remote.

**Expected result:** Two remotes.

**Completion criteria:** `git remote -v` shows `origin` (you) and `upstream` (partner).

**Hint:** `origin` is set for you.

<details>
<summary>Solution (try first)</summary>

```bash
git clone https://github.com/YOUR-USERNAME/challenge-pair.git
cd challenge-pair
git remote add upstream https://github.com/PARTNER-USERNAME/challenge-pair.git
git remote -v
```

</details>

## 3. Create a feature branch

**Objective:** Isolate your change.

**Instructions:** Create `feature/intro`, add `intro-YOUR-USERNAME.md`, commit and push.

**Expected result:** The branch is on your fork.

**Completion criteria:** GitHub offers to open a pull request.

**Hint:** The first push needs `-u`.

<details>
<summary>Solution (try first)</summary>

```bash
git switch -c feature/intro
echo "Hello from YOUR-USERNAME" > intro-YOUR-USERNAME.md
git add intro-YOUR-USERNAME.md
git commit -m "Add introduction"
git push -u origin feature/intro
```

</details>

## 4. Resolve a simulated README conflict

**Objective:** Combine two edits to one line.

**Instructions:** Follow the throwaway-folder setup in [merge conflicts](../05-branches-and-pull-requests/merge-conflicts.md), but choose your own text. Produce a final line that both "authors" would accept.

**Expected result:** A merge commit and no markers.

**Completion criteria:** `git status` is clean and the file has no `<<<<<<<`.

**Hint:** Edit, remove markers, add, commit.

<details>
<summary>Solution (try first)</summary>

```bash
# after editing README.md
git add README.md
git commit -m "Resolve date conflict"
```

</details>

## 5. Submit a pull request

**Objective:** Propose your change.

**Instructions:** Open a pull request from `feature/intro` to your partner's `main` with a useful description.

**Expected result:** An open pull request.

**Completion criteria:** Title and description explain what and why.

**Hint:** Check base and compare.

<details>
<summary>Solution (try first)</summary>

On your fork click **Compare & pull request**, check the base repository is your partner's, then **Create pull request**.

</details>

## 6. Review a contribution

**Objective:** Give useful feedback.

**Instructions:** Review your partner's pull request: comment on a line, then approve or request changes. The owner merges.

**Expected result:** A submitted review.

**Completion criteria:** At least one specific, respectful comment.

**Hint:** Open **Files changed**.

<details>
<summary>Solution (try first)</summary>

**Files changed → +** on a line **→ Add comment**, then submit the review.

</details>
