# Your First Project

[Module 04](README.md)

Choose A, B or C. Use only one for a given repository.

## A. GitHub website

1. Click **+ → New repository**.
2. Name it `github-101-practice`, choose **Public**, select **Add a README file**, and create it.
3. Use **Add file → Create new file** to create `about-me.md`, then commit.
4. Repeat for `skills.md`.

## B. Create on GitHub, then clone (recommended CLI route)

1. Create the repository **with** a README, as in A steps 1 and 2.
2. Clone it:

   ```bash
   git clone https://github.com/YOUR-USERNAME/github-101-practice.git
   cd github-101-practice
   ```

3. Create `about-me.md` and `skills.md` in VS Code (`code .`), add a line or two to each, and save.
4. Commit and push:

   ```bash
   git status
   git add about-me.md skills.md
   git commit -m "Add about me and skills"
   git push
   ```

## C. Start locally, then connect

1. On GitHub, create `github-101-practice` **empty**: no README, license or `.gitignore`.
2. Locally, create the folder:

   ```bash
   mkdir github-101-practice
   cd github-101-practice
   git init
   ```

3. Create `README.md`, `about-me.md` and `skills.md` in VS Code and save them.
4. Commit, connect and push:

   ```bash
   git add README.md about-me.md skills.md
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/github-101-practice.git
   git push -u origin main
   ```

## Expected result

Refresh the repository page: three files and your commit message are shown.

If Git asks you to sign in, see [authentication](../00-getting-started/installation.md#signing-in-from-the-terminal).
