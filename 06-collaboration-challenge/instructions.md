# Contribution Instructions

[Challenge home](README.md) · [Template](CONTRIBUTION_TEMPLATE.md) · [Example](examples/example-contribution.md)

Replace `YOUR-USERNAME` and `INSTRUCTOR-USERNAME` everywhere. Your file name must be your GitHub username, exactly, ending in `.md`.

## Route A: command line

### 1. Fork

Open `https://github.com/INSTRUCTOR-USERNAME/github-101-workshop` and click **Fork**.

### 2. Clone your fork

Run this outside any other repository:

```bash
git clone https://github.com/YOUR-USERNAME/github-101-workshop.git
cd github-101-workshop
git remote -v
```

`origin` must show **your** username.

### 3. Branch

```bash
git switch -c add-contributor/YOUR-USERNAME
```

### 4. Add your contribution

Create `06-collaboration-challenge/contributors/YOUR-USERNAME.md` in VS Code, paste the [template](CONTRIBUTION_TEMPLATE.md), fill it in and save.

### 5. Commit

```bash
git status
git add 06-collaboration-challenge/contributors/YOUR-USERNAME.md
git commit -m "Add YOUR-USERNAME to contributors"
```

`git status` should list only your file.

### 6. Push

```bash
git push -u origin add-contributor/YOUR-USERNAME
```

### 7. Open the pull request

On your fork, click **Compare & pull request**. Check:

- base repository: `INSTRUCTOR-USERNAME/github-101-workshop`, base: `main`
- head repository: `YOUR-USERNAME/github-101-workshop`, compare: `add-contributor/YOUR-USERNAME`

Fill in the description and create the pull request.

## Route B: browser only

1. **Fork** the repository.
2. In your fork, open the branch menu, type `add-contributor/YOUR-USERNAME` and create the branch.
3. Open `06-collaboration-challenge/contributors`, then **Add file → Create new file**.
4. Name it `YOUR-USERNAME.md`, paste the filled template and commit to your new branch.
5. Choose **Contribute → Open pull request**.

## If changes are requested

Edit the same file on the same branch, commit and push. The pull request updates itself. Do not open a new one.

## After it is merged

Use **Sync fork** on your fork's `main`, or:

```bash
git remote add upstream https://github.com/INSTRUCTOR-USERNAME/github-101-workshop.git
git switch main
git pull upstream main
git push origin main
```
