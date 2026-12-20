# Part 2 — Create Your Special GitHub Profile Repository

[Home](../README.md) · Previous: [Git basics](01-git-basics.md) · Next: [Collaboration challenge](03-collaboration-challenge.md)

**Time:** 0:40 – 1:10 (30 minutes)

GitHub has a secret feature: when you create a **public repository with the exact same name as your GitHub username**, its `README.md` appears right on top of your GitHub profile!

---

## Step 1 — Create the special repository on GitHub

1. Click **+ → New repository** in the top-right corner of GitHub.
2. Under **Repository name**, type your **exact GitHub username** (`YOUR-USERNAME`).
   - GitHub will show a green message: *"You found a secret!"*
3. Select **Public**.
4. Check **Add a README file**.
5. Click **Create repository**.

## Step 2 — Clone it to your laptop

Replace `YOUR-USERNAME` with your GitHub username:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-USERNAME.git
cd YOUR-USERNAME
git status
```

## Step 3 — Write your `README.md` using this basic syntax

Open the folder in VS Code (`code .`), open `README.md`, replace its contents with the template below, customize your details, and **save the file**:

```markdown
# Hi there, I'm YOUR-NAME 👋

I'm a **YEAR** engineering student passionate about **YOUR-DOMAIN**.

## About me
- 🎓 Studying: Branch / Degree
- 🌱 Currently learning: Git, GitHub, and ...
- 💡 Interested in: Web Development / AI/ML / Cloud / ...

## Tech stack
- Languages: Python, C++, JavaScript
- Tools: Git, GitHub, VS Code

## Connect with me
- GitHub: [@YOUR-USERNAME](https://github.com/YOUR-USERNAME)
- LinkedIn: [Your Name](https://linkedin.com/in/YOUR-LINKEDIN)
```

> **Quick Markdown tips:** `#` = heading, `**text**` = bold, `- item` = bullet point, `[label](url)` = link.

## Step 4 — Stage, commit, and push

```bash
git status
git add README.md
git status
git commit -m "Add my GitHub profile README"
git log --oneline
git push
```

*(If a browser pop-up asks to sign into GitHub on Windows, click **Sign in with your browser**.)*

## Step 5 — Check your GitHub profile!

Go to `https://github.com/YOUR-USERNAME` and refresh. Your new profile README should now appear right at the top!

---

## Quick check

- [ ] Repository name matches your exact GitHub username.
- [ ] `README.md` is pushed and visible on your GitHub profile page.
